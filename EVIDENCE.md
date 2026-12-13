# Validation evidence

The supplied workflow SHA-256 is
`8baf01b2f22951c2d25eaec470669c642a16a09431178e1a0109f90849de05cf`.
The source validation checks the original bytes, 25 root nodes, one 13-node
subgraph, 70 links, selected model paths and enabled LoRA entries. Preserve
`.gitattributes` so Git transports the JSON bytes unchanged.

All eleven Hugging Face model URLs returned a one-byte HTTP 206 response for
byte 1, with a Content-Range total matching the pinned repository metadata.
The twelve known identities include the optional Civitai LoRA. Its API
metadata identifies the exact version, file ID, byte count and SHA-256.
The unauthenticated download probe encountered an HTTP 403 after redirect.
The optional model must pass the authenticated runtime range probe and local
verification before it becomes visible. GR33N is pinned to the user-supplied public Hugging Face source. The full
228,587,760-byte file downloaded without credentials, matched its locked
SHA-256, and parsed as Safetensors with 512 tensors. A fixture confirmed the
legacy character URL cannot create a second writer for the fixed model and
a conflicting digest cannot overwrite it.

## Docker dependency failure

The failing Docker step installed SAM 2 1.0 and passed `pip check` before
reaching the inline runtime assertions. Resolver replay reproduced the
dependency chain. Transparent Background 1.3.4 requires Albumentations.
Albumentations 2.0.8 and Albucore 0.0.24 both require
`opencv-python-headless`, while the existing packs require `opencv-python`.
Both distributions expose `cv2`, so the ownership check caught the conflict.
The ONNX Runtime PCI message preceded the check and was a warning.

Pinning Transparent Background to 1.2.12 preserves the `Remover(mode=..., jit=...)`
and `process(image)` interface used by the Essentials pack. Its distribution
metadata requires desktop OpenCV and has no Albumentations dependency. The
corrected resolver replay chose only desktop OpenCV 4.13.0.92. Docker
constraints disallow the other three OpenCV wheel variants before any
ComfyUI dependencies install. The runtime check names failed imports or
unexpected owners and still tests a real dilation operation. On Windows the
corrected smoke check passed with OpenCV 4.13.0.92, NumPy 2.3.5 and SAM 2 1.0,
and a duplicate-provider fixture reported both conflicting distributions.

Upstream references include [Transparent Background 1.2.12](https://pypi.org/project/transparent-background/1.2.12/),
[Transparent Background 1.3.4](https://pypi.org/project/transparent-background/1.3.4/),
[Albumentations 2.0.8](https://pypi.org/project/albumentations/2.0.8/),
and the [OpenCV package guidance](https://github.com/opencv/opencv-python).

The private-character fixture passes a URL and HF token through the actual
installer entry point alongside fixed GR33N, verifies both published files
and the character readiness marker, and checks that the redirect host sees
no HF token. It uses a simulated private repository and real local range
requests. Private account permissions are checked at Pod startup.

The ten node pack archives were downloaded and checked against the recorded
SHA-256 values. The source archive installer was exercised on those bytes.
Python checks cover model selection and placement, ZIP inputs, secret
scoping, single and multipart transfers, slow/stalled range recovery,
independent files, digest mismatch, retries and release evidence integrity.
The GitHub Actions workflow passed actionlint. The source transfer suite passed 23 tests and the release-gate suite passed 8.

The SeedVR2 release reads devices[0] while registering the DiT and VAE
schemas, so a CPU builder with no devices loses both nodes. The browser
stage supplies the saved GPU option solely for schema registration and
compiles the graph without invoking model execution. The production stage
branches from the clean runtime before this fixture is applied.

The rgthree release overrides the mode property. Its original accessor
kept a private value while frontend 1.61.13 serializes its own tracked state.
The installer delegates the accessor to the tracked native one when
available. This keeps the bypass state of the alternate Power LoRA Loader
and Image Comparer serialized correctly. The second compatibility change
normalizes directory separators at filename lookup. Both edits target the
exact pinned archive and fail the build if their source anchors move.

The local Windows CPU browser replay passed again with the corrected OpenCV and
Transparent Background package set, with all required backend classes
registered, installed-name fixtures visible, the original served byte for
byte behind the gateway, and matching first-open and reopened compiled
prompts. Both browser contexts authenticated their editor WebSocket. A
Windows PyAV compatibility stub was used for that editor-only replay.
The browser recorded canceled startup fetches. The preflight reconciles
only the exact known KoO Finisher and palette routes after a successful
same-route request, and the three known sampler settings after a successful
HTTP 200 replay. Unexpected events still block release.

GitHub Actions must run the Linux Docker build and complete the authenticated
browser gate against the container. No production image or paid GPU Pod was
launched during source packaging. Actual generation and a measured cold boot
are pending. Disk sizes and the under-ten-minute budget are estimates.
