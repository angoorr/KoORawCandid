"""Validate the immutable workflow, disk destinations and explicit asset selections."""
import hashlib
import json
from pathlib import Path, PurePosixPath
from graph_contract import stages, topology

root = Path(__file__).resolve().parents[1]
def read(path):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return result
    return json.loads((root/path).read_bytes(), object_pairs_hook=unique)

source = (root/"workflows/Original.json").read_bytes()
doc = read("workflows/Original.json")
audit = read("manifest/graph-audit.json")
assert hashlib.sha256(source).hexdigest() == audit["sha256"]
assert len(doc["nodes"]) == audit["root_nodes"] == 25
assert len(doc["definitions"]["subgraphs"]) == 1
assert len(doc["definitions"]["subgraphs"][0]["nodes"]) == audit["subgraph_nodes"] == 13
inventory = {(g.get("name","root"),n["id"],n["type"],n["mode"]) for g in stages(doc) for n in g["nodes"]}
assert inventory == {(n["graph"],n["id"],n["type"],n["mode"]) for n in read("manifest/nodes.json")}
assert sum(len(g["links"]) for g in stages(doc)) == audit["links"] == 70
topology(doc)
all_nodes = {n["id"]:n for g in stages(doc) for n in g["nodes"]}
assert all_nodes[1340]["mode"] == all_nodes[1341]["mode"] == all_nodes[1333]["mode"] == 4
assert all_nodes[1331]["widgets_values"][1] == "krea2"
assets = read("manifest/assets.lock.json")
assert len(assets) == len({a["destination"] for a in assets}) == 12
for a in assets:
    name = PurePosixPath(a["destination"])
    assert not name.is_absolute() and ".." not in name.parts
    assert a["bytes"] > 0 and len(bytes.fromhex(a["sha256"])) == 32
    assert a["urls"] and all(u.startswith("https://") for u in a["urls"])
    for id in a["nodes"]:
        row=all_nodes[id]["widgets_values"]
        if name.parts[0] == "loras":
            selected = [w for w in row if isinstance(w,dict) and w.get("lora","").replace(chr(92), "/") == "/".join(name.parts[1:])]
            assert len(selected) == 1, (id,name)
            if id == 1353:
                assert selected[0]["on"] == (not a.get("saved_off"))
        else:
            assert name.name in row, (id,name)
packs = read("manifest/packs.json")
assert len(packs) == len({p["name"] for p in packs}) == 10
assert {n["pack"] for n in read("manifest/nodes.json")} == {p["name"] for p in packs} | {"ComfyUI"}
assert "workflows/Original.json -text" in (root/".gitattributes").read_text()
print("Verified original bytes, 25 root nodes, 13 subgraph nodes, 70 links, 10 node packs and 12 pinned model identities.")
