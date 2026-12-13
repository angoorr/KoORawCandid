
"""KoOCandid graph invariants shared by static validation and CPU browser evidence."""
from collections import defaultdict, deque
from workflow_export import stages

BUNDLE_SHA256 = "b6f9a241e34fe407a2b57f549bb5bed41b973f930ed3e61603083835b3385f72"


def topology(workflow):
    result = {}
    for scope in stages(workflow):
        graph_id = scope.get("id", "root") if scope is not workflow else "root"
        assert graph_id not in result
        nodes = {str(node["id"]):node for node in scope["nodes"]}
        assert len(nodes) == len(scope["nodes"])
        boundaries = {}
        if scope is not workflow:
            boundaries = {str(scope["inputNode"]["id"]): {"outputs":scope["inputs"]},
                          str(scope["outputNode"]["id"]): {"inputs":scope["outputs"]}}
        ports = {**nodes,**boundaries}
        edges = {}
        successors = defaultdict(list)
        incoming = dict.fromkeys(ports,0)
        for raw in scope["links"]:
            x=raw if isinstance(raw,list) else [raw[k] for k in ("id","origin_id","origin_slot","target_id","target_slot","type")]
            id,a,i,b,j,kind=x
            a,b=str(a),str(b)
            output,input_ = ports[a]["outputs"][i],ports[b]["inputs"][j]
            assert id in (output.get("links") or output.get("linkIds") or []), (graph_id,id,"output")
            assert id==input_.get("link") or id in (input_.get("linkIds") or []), (graph_id,id,"input")
            assert id not in edges
            # Use port names in addition to the link identity. The pinned serializer can compact
            # unconnected widget sockets without changing the active named ports.
            edges[id]=(a,output["name"],b,input_["name"],kind)
            successors[a].append(b)
            incoming[b]+=1
        queue=deque(a for a in incoming if not incoming[a])
        seen=0
        while queue:
            seen+=1
            for b in successors[queue.popleft()]:
                incoming[b]-=1
                if incoming[b]==0: queue.append(b)
        assert seen == len(ports), graph_id
        result[graph_id]=({id: (n["type"],n["mode"]) for id,n in nodes.items()},edges)
    return result


def check_presentation(source, actual):
    observed = {str(n["id"]):n for n in actual}
    assert len(observed) == len(source["nodes"]) == len(actual)
    for node in source["nodes"]:
        live = observed[str(node["id"])]
        assert live["pos"] == node["pos"], (node["id"], "position")
        assert live["size"][0] >= node["size"][0] - 0.01, (node["id"], "width")


def check_prompt(source, compiled):
    originals = {n["id"]:n for n in source["nodes"]}
    for id, field in ((1334,"unet_name"),(1331,"clip_name"),(1330,"vae_name")):
        assert compiled[str(id)]["class_type"] == originals[id]["type"]
        assert compiled[str(id)]["inputs"][field] == originals[id]["widgets_values"][0]
    assert compiled["1331"]["inputs"]["type"] == "krea2"
    for id in (1327,1335,1336,1352,1339):
        assert compiled[str(id)]["class_type"] == originals[id]["type"], id
    assert not {"1333","1341","1346","1347"} & compiled.keys(), "Inactive or virtual node reached the API prompt"
    loras = [v for k,v in compiled["1353"]["inputs"].items() if k.startswith("lora_")]
    expected = [v for v in originals[1353]["widgets_values"] if isinstance(v,dict) and "lora" in v]
    selected = {v["lora"]:v for v in loras if isinstance(v,dict) and v.get("on")}
    assert selected == {v["lora"]:{k:v[k] for k in ("lora","on","strength")} for v in expected if v["on"]}, "Enabled LoRA filenames or strengths changed"


def representation_differences(source, actual):
    try:
        assert topology(source) == topology(actual), "Saved graph nodes, modes or named links changed"
        for old,new in zip(stages(source),stages(actual),strict=True):
            old_by_id = {n["id"]:n for n in old["nodes"]}
            new_by_id = {n["id"]:n for n in new["nodes"]}
            for id in (1334,1331,1330,1353,1333,1340,146,560):
                if id in old_by_id:
                    assert old_by_id[id]["widgets_values"] == new_by_id[id]["widgets_values"], (id,"saved widgets")
    except (AssertionError,KeyError,IndexError,TypeError,ValueError) as error:
        return [{"path":"workflow.graph","change":"contract failure","detail":str(error)}]
    return []
