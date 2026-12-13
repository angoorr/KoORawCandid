# RunPod settings

| Field | Value |
|---|---|
| Pod type / GPU | Secure Cloud GPU Pod, Linux amd64, one RTX 4090 to start, with a CUDA 13.0-compatible host driver. Prefer at least 32 GB host RAM for generation and 64 GB if trying the optional SeedVR2 branch. Test both routes on the selected GPU. |
| Image | Use the immutable `ghcr.io/<owner>/koo-candid@sha256:…` from the successful publish step. |
| Registry credentials | GHCR read credentials for a private image. |
| Start command | Leave blank. |
| Container disk | **85 GB** for the base branch, or **125 GB** with SeedVR2. Allow extra reserve for a large custom character or many outputs. |
| Network volume / volume disk | None / 0 GB. Leave volume mount settings unused. |
| HTTP services | `8188` ComfyUI and `8888` JupyterLab. |
| TCP, UDP and SSH | Leave blank/off. |

| Environment variable | Value |
|---|---|
| `JUPYTER_PASSWORD` | Required. Bind a strong RunPod secret such as `{{ RUNPOD_SECRET_JupyterPassword }}`. It becomes the Jupyter login token. |
| `COMFYUI_PASSWORD` | Bind a separate strong RunPod secret such as `{{ RUNPOD_SECRET_ComfyPassword }}`. ComfyUI username is `admin`. Use a URL-safe secret 32–64 characters long. |
| `COMFYUI_PUBLIC` | Leave blank for protected ComfyUI. Set `1` and omit the ComfyUI password if you want the passwordless blue-link landing page. Anyone with the proxy URL can then use the editor and its API. JupyterLab still requires authentication. |
| `CHARACTER_LORA_URL` | Leave blank for the shipped graph. GR33N is built into the manifest. For an additional character use the direct Hugging Face file URL, for example `https://huggingface.co/<owner>/<repo>/resolve/main/<filename>.safetensors`. |
| `HF_TOKEN` | Leave blank for public sources. For a private character, bind a RunPod secret such as `{{ RUNPOD_SECRET_HuggingFaceRead }}` with read access to that repository. |
| `CHARACTER_LORA_FILENAME` / `CHARACTER_LORA_SHA256` | Leave blank for ordinary HF /resolve/ links with the correct basename. A trusted SHA-256 is required for a non-HF character URL. |
| `INSTALL_SEEDVR2` | Leave blank for the saved bypassed branch or set `1` to install its exact FP16 model and VAE. |
| `CIVITAI_TOKEN` | Optional. A secret with access to file 3062944 enables the Ultra Real V2 LoRA in the disconnected alternate loader. Leave blank for the standard generation route. |
| `MODEL_DOWNLOAD_WORKERS` | Leave blank to start one job per enabled file. Nine base, plus one for a character, two for SeedVR2 and one for the optional Civitai LoRA. |
| `MODEL_STREAMS_PER_LARGE_FILE` | Leave blank for automatic size tiers. Optional cap `1`–`4` retains a minimum of two pieces above 400 MB. |
| `MODEL_MAX_CONNECTIONS` / `MODEL_MAX_CONNECTIONS_PER_ORIGIN` | Leave blank for 32 total and up to 32 per host. Lower the per-origin value if a provider throttles concurrent requests. |
| `MODEL_TRANSFER_TIMEOUT` | Leave blank for the 3,600-second recovery deadline. The cold-start target is 600 seconds. |

Decimal disk arithmetic. Base final assets 26.23 GB + up to 25.55 GB of
multipart assembly scratch + estimated 15 GB software + 8 GB output/cache
= **74.78 GB** peak before extra reserve. SeedVR2 adds 16.98 GB of weights and
up to 16.98 GB of scratch. The Ultra Real LoRA adds 0.229 GB. For any additional character,
add its actual size plus a second copy for assembly if above 400 MB. For example a 457 MB character adds up to 0.914 GB.

Ten-minute planning budget for the base route. Allow about 180 seconds for
scheduling, image pull and extraction, 360 seconds for concurrent UI
initialization and model transfers, and 60 seconds for final verification and
proxy access. 26.23 GB in 360 seconds needs at least **72.9 MB/s aggregate**
including GR33N, before any additional character and overhead. Both SeedVR2 weights raise it to about **120.0 MB/s**
under the same budget. The ConvRot model and encoder are the largest base
files. The timing figures are estimates.

Optional GitHub Actions settings are `KOO_CANDID_BASELINE_IMAGE` for an
earlier immutable digest in the same GHCR repository, and `DOCKERHUB_IMAGE`
plus the `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` Actions secrets for
digest-preserving mirroring. These settings belong in GitHub Actions.
