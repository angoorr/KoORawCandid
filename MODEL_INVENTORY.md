# Pinned model and node inventory

Destinations are under `/opt/ComfyUI/models/`. Source links point to the pinned download objects. Exact digests and byte counts are in `manifest/assets.lock.json`.

| Asset / destination | Loader slot | MB | Source and evidence |
|---|---|---:|---|
| `diffusion_models/Krea2-Raw-int8-ConvRot.safetensors` | 1334 UNETLoader | 14132.23 | [Download](https://huggingface.co/lilcheaty/Krea2-INT8-ConvRot/resolve/030fc9dbc25471dabf5faf67edc1a7631225cb43/Krea2-Raw-int8-ConvRot.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `text_encoders/qwen3-vl-4b-heretic.safetensors` | 1331 CLIPLoader (Krea2) | 8875.71 | [Download](https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/resolve/c5bd34e940564e4b5b64286694d72f47f429c126/qwen3-vl-4b-heretic.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `vae/Wan2_1_VAE_fp32.safetensors` | 1330 VAELoader | 507.59 | [Download](https://huggingface.co/Kijai/WanVideo_comfy/resolve/8260d429d19fd7a72304cad059160b95d843913f/Wan2_1_VAE_fp32.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/realism/nicegirls_krea2.safetensors` | 1353 Power LoRA (0.90) | 114.32 | [Download](https://huggingface.co/benjamin-paine/experiments/resolve/a7ffae99848f810b846403538a0b06accca50a3a/nicegirls_krea2.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/realism/canon_krea2.safetensors` | 1353 and 1333 Power LoRA | 114.32 | [Download](https://huggingface.co/Danrisi/Canon_UltraReal/resolve/d382ea4ca59e85e5021a05e0eaacd1262e09278d/canon_krea2.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/kreabase/Famegrid Standard Krea 2.safetensors` | 1353 Power LoRA (off), 1333 alternate | 228.59 | [Download](https://huggingface.co/p3cyc/KREA2/resolve/634e9c9ac5a8cf9cb1a12da44d2c0f355d1e99ec/Famegrid%20Standard%20Krea%202.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/realism/realism_engine_krea2_v2.safetensors` | 1353 Power LoRA (0.64) | 1562.41 | [Download](https://huggingface.co/RazzzHF/realism_engine_krea2/resolve/078619d236b5ac064493c914b3fa8c866f382d99/realism_engine_krea2_v2.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/kreabase/krea2_turbo_lora_rank_64_bf16.safetensors` | 1353 and 1333 Power LoRA | 469.42 | [Download](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/loras/krea2_turbo_lora_rank_64_bf16.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `SEEDVR2/seedvr2_ema_7b_fp16.safetensors` | 560 DiT loader in bypassed 1340 | 16479.33 | [Download](https://huggingface.co/numz/SeedVR2_comfyUI/resolve/09ced71023636e9bc8cdf9cdecfb2625d1e691e8/seedvr2_ema_7b_fp16.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `SEEDVR2/ema_vae_fp16.safetensors` | 146 VAE loader in bypassed 1340 | 501.32 | [Download](https://huggingface.co/numz/SeedVR2_comfyUI/resolve/09ced71023636e9bc8cdf9cdecfb2625d1e691e8/ema_vae_fp16.safetensors) · Pinned revision, size/hash, nonzero HTTP 206 |
| `loras/krea2/realism/ultra_real_krea2_v2.safetensors` | 1333 alternate only | 228.59 | [Download](https://civitai.com/api/download/models/3182356?fileId=3062944) · Version 3182356, exact file ID 3062944 and published SHA-256. Authenticated transfer pending. |
| `loras/krea2/gr33n_KoO_000002250.safetensors` | 1353 (on at 0.80), 1333 alternate | 228.59 | [Download](https://huggingface.co/angoorr/Greenry-lora-krea2/resolve/da1a3696dac81d7049e41c0081a2d75e5a0c8ff1/gr33n_KoO_000002250.safetensors) · Pinned revision, size/hash, nonzero HTTP 206. |

## Node versions

Both generation and bypassed branches are accounted for. SetNode and GetNode register in the browser. All server-side classes are checked via `/object_info` in browser CI. `manifest/nodes.json` records every literal type, graph, node ID and mode.

| Pack | Exact version or commit | Workflow classes |
|---|---|---|
| [rgthree-comfy](https://cdn.comfy.org/rgthree/rgthree-comfy/1.0.2607232129/node.zip) | `1.0.2607232129` | `Context (rgthree)`, `Image Comparer (rgthree)`, `Power Lora Loader (rgthree)` |
| [nkd-sigmas-curve](https://cdn.comfy.org/nekodificador/nkd-sigmas-curve/1.3.2/node.zip) | `1.3.2` | `NKDSigmasCurve` |
| [comfyui-kjnodes](https://cdn.comfy.org/kijai/comfyui-kjnodes/1.1.9/node.zip) | `1.1.9` | `GetNode`, `ImageResizeKJv2`, `SetNode` |
| [comfyui_essentials](https://cdn.comfy.org/matteo/comfyui_essentials/1.1.0/node.tar.gz) | `1.1.0` | `GetImageSize+`, `ImageResize+` |
| [comfyui_ttp_toolset](https://cdn.comfy.org/ttplanet/comfyui_ttp_toolset/1.0.5/node.tar.gz) | `1.0.5` | `TTP_Image_Assy`, `TTP_Image_Tile_Batch`, `TTP_Tile_image_size` |
| [comfyui-easy-use](https://cdn.comfy.org/yolain/comfyui-easy-use/1.3.4/node.zip) | `1.3.4` | `easy convertAnything` |
| [seedvr2_videoupscaler](https://cdn.comfy.org/ainvfx/seedvr2_videoupscaler/2.5.10/node.zip) | `2.5.10` | `SeedVR2LoadDiTModel`, `SeedVR2LoadVAEModel`, `SeedVR2VideoUpscaler` |
| [koo-nodes-pack](https://github.com/kooailab/koo-nodes-pack) | `5655367671b95b1d7da58d6cce092b8c8d288282` | `KoOFinisher`, `KoOResolutionNext`, `KoOWorkflowPresetManager` |
| [res4lyf](https://github.com/ClownsharkBatwing/RES4LYF) | `0dc91c00c4c3fb38e7874fcd7a2a327765e8882c` | `ClownOptions_DetailBoost_Beta`, `ClownsharKSampler_Beta`, `ClownsharkChainsampler_Beta` |
| [comfyui-impact-pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack) | `61bd8397a18e7e7668e6a24e95168967768c2bed` | `ImpactInt` |

Core ComfyUI is pinned to [914894e84ba3cf23011d29307f9b5b9c28f9768b](https://github.com/Comfy-Org/ComfyUI/commit/914894e84ba3cf23011d29307f9b5b9c28f9768b) and frontend 1.61.13. The base image uses PyTorch 2.9.1 + CUDA 13.0. Impact Pack uses the upstream SAM 2 distribution under its canonical name `sam-2` and Python import `sam2`. One OpenCV distribution owns the `cv2` import.
