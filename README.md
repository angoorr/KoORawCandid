# KoO Candid RunPod

RunPod GPU Pod source package for **KoO Raw ConvRot Candid Setup**. The workflow at
`workflows/Original.json` is the exact supplied file. Its enabled LoRA stack,
LoRA strengths, prompt, output and bypassed routing are preserved.

## Build and publish

1. Extract this ZIP into a fresh, private GitHub repository. Include the hidden
   `.github`, `.dockerignore` and `.gitattributes` entries. Commit to `main`.
2. In Actions, open **KoOCandid image validation**. A push to `main` validates
   the package. Run it with **publish_candidate** checked to publish after the
   fresh Linux build, browser preflight and runtime smoke test pass.
3. Copy the complete immutable image reference from the Actions job summary.
   For a private GHCR image, give RunPod registry credentials with read access.
   Enter the values in [RUNPOD_SETTINGS.md](RUNPOD_SETTINGS.md).
4. Open both services in RunPod Connect. The ComfyUI landing page links to its
   editor. Protected ComfyUI asks for `admin` and the ComfyUI secret.
   JupyterLab uses the value of `JUPYTER_PASSWORD` as its login token.
5. In Container logs, distinguish service reachability, model verification and
   completion of the saved graph, including GR33N.
   The System log and Connect's image progress describe the host's pull/extraction.

## What the original opens

- Nodes 1334, 1331 and 1330 load the ConvRot Krea2 model, Heretic text encoder
  (Krea2 mode) and Wan 2.1 FP32 VAE. The two RES4LYF sampling nodes feed the
  active generation route and KoO Finisher/SaveImage.
- Power LoRA 1353 is connected and GR33N is enabled at 0.80. The installer
  downloads the exact GR33N file into `models/loras/krea2/` from its pinned
  public Hugging Face revision. Use `CHARACTER_LORA_URL` only for a separate
  character, which appears under `models/loras/character/`.
- The disconnect/bypass states of the alternate LoRA loader 1333, the SeedVR2
  subgraph 1340 and the SeedVR2 save node 1341 come from the supplied workflow.
  SeedVR2's nodes are installed in every build. Set `INSTALL_SEEDVR2=1` to
  preinstall the two exact auxiliary weights before enabling that branch.
  Do not queue that optional branch while the weights are pending.
- The image comparer references two previews from the previous machine's
  temporary session. Fresh Pods have their own temp files. Browser CI provides
  two tiny disposable images at those exact names so the preserved comparison
  state can be tested. Those fixtures stay in the test image stage.
- The Windows-style LoRA filenames are normalized at rgthree's runtime lookup.
  The original JSON remains byte-identical. If a chooser appears stale after
  the installer reports verification, reload the browser and reselect the
  path shown in [MODEL_INVENTORY.md](MODEL_INVENTORY.md).

## Downloads and storage

The nine default assets use the exact source repositories supplied in the
model list with pinned revisions, known file sizes and LFS SHA-256 digests.
Several are third-party mirrors. Their published identities are pinned to the
selected repository objects. Each download is verified before publication into
ComfyUI's models directory. The optional alternate LoRA is pinned to Civitai
file ID 3062944. Its authenticated transfer is verified on the Pod.

The model installer starts the enabled file jobs alongside both services.
Automatic per-file ranges are 1 up to 400 MB, 2 above 400 MB through 1 GB,
3 above 1 through 8 GB, and 4 above 8 GB. Model progress logs report bytes,
total and measured interval speed every five seconds, including during stalls.
If any active piece stays below 2 MB/s over 25 seconds, a fresh connection
requests the next unwritten byte. A socket read timeout can trigger earlier
for silence. Healthy pieces keep transferring. Recovery is bounded. An
unverified or non-range-capable source is never silently substituted. During
finalization, the installer assembles while hashing, validates the Safetensors
structure, and atomically publishes a single model. Working files are outside
the model chooser in `/opt/ComfyUI/.model-staging`.

The runtime uses three heavy-library layers plus the residual environment
layer. CI reconstructs the environment and checks file hashes, metadata and
symlink targets. Registry publishing uses gzip level 9 for newly compressed
layers and shows the actual compressed size, largest layer and layer count.
RunPod controls host-side pull and extraction concurrency.

## Verification and escalation

Use [MODEL_INVENTORY.md](MODEL_INVENTORY.md) for each node, exact filename,
directory, size and provenance. The full archive hashes and revision pins are
under `manifest/`. The browser release gate checks graph initialization, node
registration, workflow opening and reopening, prompt compilation, model
discovery and authentication. Its weights are filename fixtures. Actual
inference, CUDA memory and time from Deploy to readiness require a fresh GPU
Pod with the intended model sources and settings.

If a build fails, download that run's preflight artifact. It includes the
BuildKit log even if a dependency installation failed before the browser.
The first failing stage, browser events and graph diffs identify which check
needs investigation. A successful browser evidence export alone does not mean
the browser contract passed. Wait for the validated runtime step and the
optional publish step before using the digest.
