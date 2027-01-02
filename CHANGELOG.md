<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# Changelog

All notable changes to `stria-pkgs` appear in this file.

## [Unreleased]

### Added

- `pkgs/xml`: Pure-Stria XML 1.0 (Fifth Edition) and XML Namespaces 1.0 lexer, entity decoder, streaming parser, arena DOM, query helpers, and writer.
- `pkgs/wayland`: Pure-Stria Wayland 1.26 wire protocol codec, `AF_UNIX` and `SCM_RIGHTS` transport, object table, and client facade.
- `pkgs/wayland`: Generated bindings for 27 Wayland 1.26.0, wayland-protocols 1.50, and `wlr-layer-shell-unstable-v1` XML specifications.
- `pkgs/wayland`: Multi-surface `Client` roles (`Toplevel`, `Popup`, `Layer`, `Lock`), `wl_region` opaque and input regions, cursor shape support, and display FD poller helpers.
- `pkgs/wayland`: Protocol scanner enum entry `_SINCE` constants and `--extra-protocols-dir` support.
- `pkgs/x11`: Multi-window lifecycle and XID event routing, `override_redirect` popups and tooltips, 32-bit ARGB visuals, EWMH dock struts, and display FD poller helpers.
- `pkgs/wayland`: Pure-Stria Wayland protocol scanner (`pkgs/wayland/tools/scanner`) built on `pkgs/xml`, with SHA-256 verification and `--check` drift detection.
- `pkgs/wayland`: Sealed `MemFd` `wl_shm` multi-buffered pool, `zwp_linux_dmabuf_v1` v6 helpers, and `wp_linux_drm_syncobj_v1` helpers.
- `pkgs/wayland`: Pure-Stria XKB v1 keymap parser and Linux `evdev` gamepad manager with `inotify` hotplug and rumble.
- `examples/hello_window`: Standalone native ELF64 Wayland smoke-test example.
- `pkgs/vulkan`: Pure-Stria Vulkan 1.2/1.3 dynamic `libvulkan.so.1` loader, `CFn` dispatch tables, layered GPU runtime, WSI/DMA-BUF export helpers, and headless offscreen rendering.
- `pkgs/vulkan`: Three-tier `GpuAllocator` (slab, coalescing free-list, and dedicated fallback), dual-source blending, stencil and MSAA graphics pipelines, and `RenderTargetImage` and `PingPongTargets` helpers.
- `pkgs/vulkan`: Pure-Stria Khronos `vk.xml` registry scanner (`pkgs/vulkan/tools/scanner`) built on `pkgs/xml`, with `--check` drift detection.
- `examples/hello_vulkan`: Standalone native ELF64 Wayland and Vulkan rotating-triangle example with zero-copy DMA-BUF presentation and `wl_shm` fallback.
- `pkgs/audio`: Lock-free `@no_drop_alloc` real-time PCM mixer over `SpscRing` with 128 voices, Hermite resampling, spatial DSP, phase-locked stems, and master limiter.
- `pkgs/audio`: Dynamic `libpipewire-0.3.so.0` and Linux ALSA `/dev/snd/pcm*` `ioctl` backends, unified fallback facade, and deterministic offline WAV renderer.
- `pkgs/codecs`: Pure-Stria PNG Third Edition (with APNG and adaptive filtering), m77 planar pack codec, and WAV/WAVE_FORMAT_EXTENSIBLE/RF64 codecs.
- `pkgs/codecs`: Pure-Stria Ogg RFC 3533 demuxer/muxer, Vorbis I decoder with O(N log N) FFT IMDCT, and FMOD FSB5 Vorbis packet rebuilder.
- `pkgs/codecs`: Pure-Stria ITU-T T.81 Baseline and Progressive JPEG decoder with 10-bit Huffman lookup, EXIF orientation, SIMD 8x8 IDCT, and SIMD YCbCr conversion.
- `pkgs/codecs`: Pure-Stria WebP decoder supporting VP8L lossless transforms, LZ77 color cache, VP8 lossy keyframes with SIMD transforms and loop filters, and VP8X with ALPH.
- `pkgs/svg`: Pure-Stria SVG DOM, path, style, and transform parser over `pkgs/xml` with analytic anti-aliased RGBA8 rasterization and quadratic Bezier vector extraction.
- `pkgs/font`: Pure-Stria OpenType 1.9 (`glyf` and CFF Type 2) and TTC parser with `cmap`, `kern`, and `GPOS` kerning.
- `pkgs/font`: Analytic, SDF, and MSDF glyph rasterizers, skyline glyph atlas packer, and UTF-8 text layout with wrapping, alignment, and caret hit testing.
- `pkgs/font`: System `FontCatalog` discovery, Fontconfig XML alias parsing, CSS best-match resolution, and ordered `FallbackChain` lookup.
- `pkgs/font`: OpenType `GSUB`/`GPOS`/`GDEF` complex shaping, SIMD-accelerated UAX #9 BiDi, and UAX #14 line breaking.
- `pkgs/font`: `COLR`/`CPAL` and `CBDT`/`CBLC` color emoji decoding and `fvar`/`avar`/`gvar`/`HVAR` variable-font outline and metric interpolation.
- `pkgs/font`: Rich multi-style text layout with ellipsis and selection geometry, 4-subpixel-bin atlases, and SIMD 5-tap LCD subpixel rasterization.
- `pkgs/bcn`: Pure-Stria BC1 through BC7 block decoders (BC1 to BC5, BC6H UF16/SF16, BC7 modes 0 to 7), BC1/BC3/BC4/BC5 encoders, and pixel converters.
- `pkgs/lzma`: Pure-Stria LZMA1 raw, `.lzma` Alone (exact-size and EOS streaming), and XZ LZMA2 chunked encoder and decoder verified against `liblzma`.
- `pkgs/unity`: Pure-Stria UnityFS v6 to v8, `UnityRaw`, and `UnityWeb` bundle reader with lazy LZ4 and `pkgs/lzma` decompression.
- `pkgs/unity`: Pure-Stria SerializedFile v9 to v22+ TypeTree reader and `Texture2D` (via `pkgs/bcn`), `AudioClip`, `TextAsset`, `Sprite`, and `AssetBundle` extractors.
- `pkgs/platform`: Pure-Stria SDL3-style window, `EventQueue`, zero-allocation `InputState`, `FrameTimer`, `FixedStep`, and `AudioEngine` platform shell.
- `pkgs/platform`: `SDL_GPU`-style `GpuDevice` with `linear` copy, render, and compute passes, DMA-BUF/`wl_shm`/headless presenters, and `examples/hello_platform`.
- `pkgs/platform`: Multi-surface `SurfaceTable` sharing one `GpuDevice` across `Toplevel`, `Popup`, `Layer`, and `Lock` roles with `supports_role` capability checks.
- `pkgs/platform`: Event-driven `std/sys/poller` `wait_events` loop with external FD registration, surface-scoped events, dirty-surface tracking, and SIMD RGBA-to-BGRA swizzle.
- `pkgs/2d`: Pure-Stria NaN-safe 2D math, 48-byte `Vertex2D`, `Camera2D`, TexturePacker JSON atlases, AngelCode BMFont parsers, and skyline `DynamicAtlas`.
- `pkgs/2d`: Zero-GC SoA `Batch2D` with transform and scissor stacks, frustum culling, stable sorting, and Analytic, SDF, MSDF, BMFont, and fallback text.
- `pkgs/2d`: Multi-frame Vulkan `Renderer2D` with five blend modes including `Multiply`, offscreen targets, screen grab, custom materials, and `examples/hello_2d`.
- `pkgs/2d`: Native SDF and glass renderer with `QuadInst`, `StrokeInst`, `ClipRect`, `SdfFrameEncoder`, `SdfRenderer`, dual-pass Kawase backdrop blur, and offscreen opacity layers.
- `pkgs/ui`: Pure-Stria zero-FFI UI core engine with four-phase SoA frames, linear `Group` pairing, `SignalGraph`, four-sweep O(N) layout, and Fenwick virtual lists.
- `pkgs/ui`: Analytical springs, FLIP transitions, fade-exit ghosts, SIMD 4-wide hit-testing, focus scopes, chorded shortcuts, undo stack, reactive themes, and accessibility diffing.
- `pkgs/ui`: Multi-pass `ShaderEffect` nodes with 256-byte std140 uniforms, ordered `RenderPlan` source capture, 2-tier 512-entry SPIR-V cache, DMA-BUF `LeaseTracker`, and zero-alloc FFT `AudioSpectrumFeed`.
- `pkgs/ui_inspect`: Headless UI calipers with `FakeShell`, `OutlineText`, deterministic `Tape` replay, 18-rule layout linter, `DrawList` frame audits, and zero-alloc checks.
- `pkgs/dbus`: Pure-Stria zero-FFI D-Bus v0.43 wire codec, SIMD validators, `AF_UNIX` and `SCM_RIGHTS` transport, and SASL `EXTERNAL` auth. Also adds match rules, XML introspection via `pkgs/xml`, and a client/service `Connection`.
- `pkgs/ui_dsl`: Pure-Stria `.sui` declarative UI frontend, SIMD lexer, static typechecker, capability and write-only `SecretSink` validator, and flat SoA `SuiIr`.
- `pkgs/ui_dsl`: AOT Stria v0.4 source generator and fuel-metered 8-byte `@flat` bytecode `ExprVm` over a lazy push-pull Reactive DAG.
- `pkgs/ui_dsl`: Atomic `std/sys/watch` `HotReloader`, `openat(O_NOFOLLOW)` `PathSafety` loader, and static SPIR-V fragment validator.
- `pkgs/ui_dsl`: Canonical idempotent `.sui` formatter with comment preservation, static linter (`SUI-L001` through `SUI-L009`), and pure-Stria JSON-RPC 2.0 LSP server.
- `pkgs/ui_kit`: Pure-Stria zero-FFI widget kit (`stria_ui_kit`) with a 184-icon symbolic vector catalog, freedesktop aliases, and SIMD `DrawList` icon rendering.
- `pkgs/ui_kit`: Action/toggle controls, range inputs, text and write-only zeroizing `SecretSink` password fields, overlays, virtualized views, and desktop settings widgets.
- `pkgs/ui_kit`: Headless `ui_inspect` verification across Dark, Light, and HighContrast themes, three densities, and RTL with zero lint findings and zero warm-frame heap allocations.
- `pkgs/ui_storybook`: Pure-Stria UI storybook (`stria_ui_storybook`) with 456 addressable stories across 9 categories, interactive gallery shell, live `.sui` hot-reloader, and inline 18-rule `lint_layout` overlay inspector.
- `pkgs/ui_storybook`: Headless CLI (`--list`, `--story`, `--shot`, `--tour`) with Vulkan offscreen rendering, software SDF fallback, and verified `stria_codecs` PNG capture.
- `pkgs/ui_runtime`: Full-stack UI runtime bridge connecting `stria_ui`, `stria_2d`, `stria_vulkan`, `stria_platform`, `stria_font`, `stria_svg`, `stria_codecs`, `stria_dbus`, and `stria_ui_dsl`.
- `pkgs/ui_runtime`: Owned-device and borrowed-Vulkan `RenderBridge`, headless multi-pass Vulkan `PingPongTargets` execution, AT-SPI2 D-Bus bridge, multi-surface `RuntimeSession`, and unified `RuntimeAssets`.
- CI smoke check and documentation for consuming individual packages through `git` dependencies with `subdir`.

### Changed

- Move all 11 library packages under `pkgs/` and all 4 standalone examples under `examples/`.
- Rename `pkgs/vulkan/tools/vk_scanner` to `pkgs/vulkan/tools/scanner`.
- Nest flat input, backend, and decoder modules under subdirectories in `pkgs/wayland`, `pkgs/audio`, and `pkgs/bcn`.
- Shorten redundant module filenames across `pkgs/wayland`, `pkgs/audio`, `pkgs/codecs`, `pkgs/font`, `pkgs/unity`, and `pkgs/2d`.
- Split combined modules in `pkgs/bcn` (`decode/{common,bc1..bc7}`), `pkgs/unity` (`assets/{text,sprite,bundle}`), and `pkgs/2d` (`atlas/{types,packer,dynamic}`, `text/{bmfont,layout,ttf}`, `gpu/{blend,renderer}`).
- Move package integration tests under `src/tests/integration.stria` in `pkgs/xml`, `pkgs/vulkan`, and `pkgs/audio`.
- Replace the Python Wayland protocol generator (`gen_protocols.py`) with the pure-Stria `pkgs/wayland/tools/scanner` package.
