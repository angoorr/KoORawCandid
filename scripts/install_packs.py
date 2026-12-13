"""Install the exact pinned node archives and collect their audited requirements."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tomllib
from urllib.request import urlopen
from zipfile import ZipFile

from packaging.requirements import Requirement

ROOT = Path("/opt/ComfyUI/custom_nodes")


def get_archive(pack):
    with urlopen(pack["url"], timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != pack["sha256"]:
        raise ValueError(f"{pack['name']}: node archive checksum mismatch")
    return data


def install_packs(packs, root=ROOT, archive=get_archive):
    requirements = set()
    for pack in packs:
        target = root / pack["name"]
        with ZipFile(io.BytesIO(archive(pack))) as zip_file:
            for member in zip_file.infolist():
                parts = PurePosixPath(member.filename).parts
                if not parts or any(p in ("/","..") or ":" in p or chr(92) in p for p in parts):
                    raise ValueError(f"{pack['name']}: unsafe node archive path")
                parts = parts[1:] if pack.get("strip_root") else parts
                if not parts or member.is_dir():
                    continue
                path = target.joinpath(*parts)
                path.parent.mkdir(parents=True, exist_ok=True)
                with zip_file.open(member) as src, path.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
        if not (target/"__init__.py").is_file():
            raise ValueError(f"{pack['name']}: Python node entry point missing")
        txt = target / "requirements.txt"
        if txt.is_file():
            requirements.update(line.strip() for line in txt.read_text(encoding="utf-8-sig").splitlines()
                                if line.strip() and not line.lstrip().startswith("#"))
        pyproject = target / "pyproject.toml"
        if pyproject.is_file():
            requirements.update(tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"].get("dependencies", []))

    discarded = {"opencv-python-headless", "git+https://github.com/facebookresearch/sam2",
                 "sam2 @ git+https://github.com/facebookresearch/sam2", "res4lyf"}
    requirements.difference_update(discarded)
    # The Essentials Remover call works with this version. Newer releases
    # introduce Albumentations, which brings in a second cv2 distribution.
    requirements.update({"transparent-background==1.2.12", "opencv-python==4.13.0.92",
                         "rembg==2.0.76", "numba==0.63.1",
                         "numpy==2.3.5", "diffusers==0.36.0", "peft==0.18.1"})
    for raw in requirements:
        Requirement(raw)

    # rgthree's Linux basename fallback cannot resolve backslashes from Windows JSON.
    # Normalize at lookup, preserving the import/export and the original source bytes.
    lookup = root/"rgthree-comfy/py/power_prompt_utils.py"
    body = lookup.read_text(encoding="utf-8")
    anchor = "  if file_path in lora_paths:\n"
    if body.count(anchor) != 1:
        raise ValueError("Re-audit the exact rgthree path compatibility anchor before updating")
    normalize = '  file_path = file_path.replace(chr(92), os.sep).replace("/", os.sep)\n'
    lookup.write_text(body.replace(anchor, normalize+anchor, 1), encoding="utf-8")
    # rgthree's own mode accessor shadows the frontend's tracked native accessor.
    base = root/"rgthree-comfy/web/comfyui/base_node.js"
    body = base.read_text(encoding="utf-8")
    old = """        defineProperty(this, "mode", {
            get: () => {
                return this.rgthree_mode;
            },
            set: (mode) => {
                if (this.rgthree_mode != mode) {
                    const oldMode = this.rgthree_mode;
                    this.rgthree_mode = mode;
                    this.onModeChange(oldMode, mode);
                }
            },
        });
"""
    new = """        const nativeMode = Object.getOwnPropertyDescriptor(LGraphNode.prototype, "mode");
        defineProperty(this, "mode", {
            get: () => nativeMode?.get ? nativeMode.get.call(this) : this.rgthree_mode,
            set: (mode) => {
                const oldMode = this.mode;
                if (oldMode !== mode) {
                    if (nativeMode?.set) nativeMode.set.call(this, mode);
                    else this.rgthree_mode = mode;
                    this.onModeChange(oldMode, mode);
                }
            },
        });
"""
    if body.count(old) != 1:
        raise ValueError("Re-audit the exact rgthree mode accessor before updating")
    base.write_text(body.replace(old,new), encoding="utf-8")
    return sorted(requirements)


if __name__ == "__main__":
    packs = json.loads(Path("/tmp/packs.json").read_text())
    Path("/tmp/pack-requirements.txt").write_text("\n".join(install_packs(packs))+"\n")
