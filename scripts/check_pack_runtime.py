"""Verify shared modules and fail with the exact reason before browser CI."""
from importlib import import_module
from importlib.metadata import packages_distributions, version

from packaging.utils import canonicalize_name

sam_version = version("sam-2")
if sam_version != "1.0":
    raise SystemExit(f"SAM 2 distribution version mismatch. Expected 1.0, found {sam_version}.")

owners = packages_distributions().get("cv2", [])
if [canonicalize_name(name) for name in owners] != ["opencv-python"]:
    raise SystemExit(f"Expected exactly one cv2 distribution (opencv-python). Found {owners!r}.")
for name in ("cv2","numpy","segment_anything","sam2","piexif","numba","onnxruntime",
             "diffusers","peft","rotary_embedding_torch","transparent_background"):
    print(f"Checking import {name}",flush=True)
    import_module(name)

import cv2
import numpy

image = numpy.zeros((3,3),dtype=numpy.uint8)
image[1,1] = 1
dilated = cv2.dilate(image,numpy.ones((3,3),dtype=numpy.uint8))
if dilated.shape != image.shape or not numpy.all(dilated == 1):
    raise SystemExit(f"OpenCV dilation returned unexpected pixels: {dilated.tolist()!r}.")
print(f"Verified SAM 2 {sam_version}, cv2 ownership {owners!r}, and OpenCV dilation.",flush=True)
