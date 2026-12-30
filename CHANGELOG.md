<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# Changelog

All notable changes to `stria-pkgs` appear in this file.

## [Unreleased]

### Added

- `stria-xml`: Pure-Stria XML 1.0 (Fifth Edition) and XML Namespaces 1.0 lexer, entity decoder, streaming pull parser, arena DOM, query helpers, and writer.
- `stria-wayland`: Pure-Stria Wayland 1.26 wire protocol codec, `AF_UNIX` + `SCM_RIGHTS` transport, object table, and client facade.
- `stria-wayland`: Generated bindings for 25 Wayland 1.26.0 and wayland-protocols 1.50 XML specifications.
- `stria-wayland`: Pure-Stria Wayland protocol scanner (`stria-wayland/tools/scanner`) built on `stria-xml`, with SHA-256 verification and `--check` drift detection.
- `stria-wayland`: Sealed `MemFd` `wl_shm` multi-buffered pool, `zwp_linux_dmabuf_v1` v6 helpers, and `wp_linux_drm_syncobj_v1` helpers.
- `stria-wayland`: Pure-Stria XKB v1 keymap parser and Linux `evdev` gamepad manager with `inotify` hotplug and rumble.
- `stria-wayland`: Standalone `hello_window` native ELF64 example.
- `stria-vulkan`: Pure-Stria Vulkan 1.2/1.3 dynamic `libvulkan.so.1` loader, `CFn` dispatch tables, layered GPU runtime (devices, memory, buffers, images, samplers, SPIR-V pipelines, linear command recording, sync2 barriers, dynamic rendering), WSI/DMA-BUF export helpers, and headless offscreen rendering.
- `stria-vulkan`: Pure-Stria Khronos `vk.xml` registry scanner (`stria-vulkan/tools/vk_scanner`) built on `stria-xml`, with `--check` drift detection.
- `stria-vulkan`: Standalone `hello_vulkan` native ELF64 Wayland and Vulkan rotating-triangle example with zero-copy DMA-BUF presentation and `wl_shm` fallback.
- `stria-audio`: Lock-free `@no_drop_alloc` real-time PCM mixer over `SpscRing` with 128 voices, Hermite resampling, spatial DSP, phase-locked stems, and master limiter.
- `stria-audio`: Dynamic `libpipewire-0.3.so.0` and Linux ALSA `/dev/snd/pcm*` `ioctl` backends, unified fallback facade, and deterministic offline WAV renderer.
- `stria-codecs`: Pure-Stria PNG Third Edition (with APNG and adaptive filtering), m77 planar pack codec, and WAV/WAVE_FORMAT_EXTENSIBLE/RF64 codecs.
- `stria-codecs`: Pure-Stria Ogg RFC 3533 demuxer/muxer, Vorbis I decoder with O(N log N) FFT IMDCT, and FMOD FSB5 Vorbis packet rebuilder.
- `stria-font`: Pure-Stria OpenType 1.9 (`glyf` simple/compound and CFF Type 2 including CID-keyed `FDArray`/`FDSelect`) and TTC parser with `cmap` 0/4/6/10/12/13/14, `kern`, and `GPOS` PairPos kerning.
- `stria-font`: Analytic coverage, SDF, and MSDF glyph rasterizers, skyline glyph atlas packer, and UTF-8 text layout with wrapping, alignment, hit testing, and caret positioning.
- `stria-bcn`: Pure-Stria Khronos/D3D BC1 through BC7 texture block decoders (BC1, BC2, BC3, BC4/BC5 UNORM/SNORM, BC6H UF16/SF16, and BC7 modes 0–7), BC1/BC3/BC4/BC5 encoders, and pixel format converters.
- `stria-lzma`: Pure-Stria LZMA1 raw, `.lzma` Alone (exact-size and EOS streaming), and XZ LZMA2 chunked encoder and decoder verified against `liblzma`.
- `stria-unity`: Pure-Stria UnityFS v6 to v8, `UnityRaw`, and `UnityWeb` bundle reader with lazy LZ4 and `stria-lzma` decompression.
- `stria-unity`: Pure-Stria SerializedFile v9 to v22+ TypeTree reader and `Texture2D` (via `stria-bcn`), `AudioClip`, `TextAsset`, `Sprite`, and `AssetBundle` extractors.
- `stria-platform`: Pure-Stria SDL3-style window, `EventQueue`, zero-allocation `InputState`, `FrameTimer`, `FixedStep`, and `AudioEngine` platform shell.
- `stria-platform`: `SDL_GPU`-style `GpuDevice` with `linear` copy, render, and compute passes, DMA-BUF/`wl_shm`/headless presenters, and `hello_platform` example.
- `stria-2d`: Pure-Stria NaN-safe 2D math, 48-byte `Vertex2D`, `Camera2D`, TexturePacker JSON atlases, AngelCode BMFont parsers, and skyline `DynamicAtlas`.
- `stria-2d`: Zero-GC SoA `Batch2D` with transform and scissor stacks, frustum culling, stable sorting, and Analytic, SDF, MSDF, BMFont, and 5x7 fallback text.
- `stria-2d`: Multi-frame Vulkan `Renderer2D` with five blend modes including `Multiply`, offscreen targets, screen grab, custom material hooks, and `hello_2d`.
- CI smoke check and documentation for consuming individual packages through `git` dependencies with `subdir`.

### Changed

- Replace the Python Wayland protocol generator (`gen_protocols.py`) with the pure-Stria `stria-wayland/tools/scanner` package.
