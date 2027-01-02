<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# stria-pkgs

This repository provides first-party pure-Stria library packages for XML, Wayland, X11, Vulkan, audio, codecs, and fonts.
It also includes BCn textures, LZMA, Unity containers, platform shells, 2D rendering, D-Bus, UI engines, widget kits, `.sui` markup, and a UI storybook.
Every package builds as a member of the root Stria virtual workspace.

## Libraries

| Library | Directory | Status | Description |
| --- | --- | --- | --- |
| `stria_xml` | `pkgs/xml/` | Active | Provides a pure-Stria XML 1.0 and Namespaces 1.0 streaming parser, arena DOM, query API, and writer. |
| `stria_wayland` | `pkgs/wayland/` | Active | Provides a pure-Stria Wayland 1.26 client, protocol bindings, an XKB keymap parser, and Linux `evdev` gamepad support. |
| `stria_x11` | `pkgs/x11/` | Active | Provides a pure-Stria zero-FFI X11R7.7 client with MIT-SHM, DRI3/Present, RandR, XInput2, XKB, ICCCM/EWMH, and selection/XDND support. |
| `stria_codecs` | `pkgs/codecs/` | Active | Provides pure-Stria PNG Third Edition (with APNG), JPEG, WebP, m77 planar, WAV/RF64, Ogg RFC 3533, Vorbis I, FSB5, and MP3 codecs. |
| `stria_svg` | `pkgs/svg/` | Active | Provides a pure-Stria SVG parser, analytic anti-aliased RGBA8 rasterizer, and GPU-ready quadratic Bezier vector extractor over `stria_xml`. |
| `stria_vulkan` | `pkgs/vulkan/` | Active | Provides a pure-Stria Vulkan 1.2/1.3 dynamic loader, `vk.xml` bindings, GPU pipelines, Wayland/X11 WSI, DMA-BUF helpers, and headless rendering. |
| `stria_audio` | `pkgs/audio/` | Active | Provides a lock-free `@no_drop_alloc` real-time PCM mixer, spatial DSP, dynamic PipeWire and Linux ALSA backends, and offline rendering. |
| `stria_font` | `pkgs/font/` | Active | Provides pure-Stria OpenType parsing, GSUB/GPOS shaping, BiDi, line breaking, color emoji, variable fonts, font discovery, LCD/SDF/MSDF rasterizers, and rich text layout. |
| `stria_bcn` | `pkgs/bcn/` | Active | Provides pure-Stria Khronos/D3D BC1 through BC7 texture block decoding (BC1 to BC5, BC6H UF16/SF16, BC7 modes 0 to 7), BC1/BC3/BC4/BC5 encoding, and pixel format conversion. |
| `stria_lzma` | `pkgs/lzma/` | Active | Provides pure-Stria LZMA1, `.lzma` Alone (exact and streaming EOS), and XZ LZMA2 chunked compression and decompression. |
| `stria_unity` | `pkgs/unity/` | Active | Provides pure-Stria UnityFS/UnityRaw/UnityWeb bundle, SerializedFile, TypeTree, and built-in asset readers built on `stria_lzma` and `stria_bcn`. |
| `stria_platform` | `pkgs/platform/` | Active | Provides an SDL3-style window, input, `linear` GPU pass, audio, and frame-pacing shell over `stria_wayland`, `stria_x11`, `stria_vulkan`, and `stria_audio`. |
| `stria_2d` | `pkgs/2d/` | Active | Provides zero-GC 2D sprite/shape/curve batching, TexturePacker and BMFont atlases, Analytic/SDF/MSDF text, and a multi-frame Vulkan renderer. |
| `stria_ui` | `pkgs/ui/` | Active | Provides a pure-Stria zero-FFI UI core engine with four-phase SoA frames, layout, springs, themes, accessibility, multi-pass `ShaderEffect`, SPIR-V cache, DMA-BUF leases, and FFT audio spectrum. |
| `stria_ui_inspect` | `pkgs/ui_inspect/` | Active | Provides headless UI calipers with `FakeShell`, `OutlineText`, deterministic `Tape` replay, an 18-rule layout linter, and `DrawList` frame audits. |
| `stria_dbus` | `pkgs/dbus/` | Active | Provides a pure-Stria zero-FFI D-Bus v0.43 wire codec, `AF_UNIX` and `SCM_RIGHTS` transport, SASL `EXTERNAL` auth, XML introspection, and client/service connection. |
| `stria_ui_dsl` | `pkgs/ui_dsl/` | Active | Provides a pure-Stria `.sui` compiler, AOT code generator, bytecode VM, reactive DAG, hot-reloader, formatter, static linter, and LSP server. |
| `stria_ui_kit` | `pkgs/ui_kit/` | Active | Provides a pure-Stria zero-FFI widget kit with 184 symbolic vector icons, controls, text and `SecretSink` password inputs, overlays, virtualized views, and desktop widgets. |
| `stria_ui_storybook` | `pkgs/ui_storybook/` | Active | Provides a 456-story widget and `.sui` catalog, interactive gallery shell with inline lint overlay, headless CLI tour runner, and offscreen PNG capture. |
| `stria_ui_runtime` | `pkgs/ui_runtime/` | Active | Provides the full-stack UI runtime bridge connecting `stria_ui`, `stria_2d`, `stria_vulkan`, `stria_platform`, `stria_font`, `stria_svg`, `stria_codecs`, `stria_dbus`, and `stria_ui_dsl`. |

## Build

Set `STRIA_STD_DIR` to the Stria standard library directory and run the `stria` compiler from the repository root:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria check .
STRIA_STD_DIR=../Stria/std ../Stria/build/stria test .
```

Build the pure-Stria Wayland protocol scanner (`pkgs/wayland/tools/scanner`, built on `pkgs/xml`) and verify generated
bindings:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native pkgs/wayland/tools/scanner -o /tmp/stria_wayland_scanner
/tmp/stria_wayland_scanner --check --out-dir pkgs/wayland/src/protocol
```

Build the pure-Stria Vulkan registry scanner (`pkgs/vulkan/tools/scanner`, built on `pkgs/xml`) and verify generated
bindings:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native pkgs/vulkan/tools/scanner -o /tmp/stria_vk_scanner
/tmp/stria_vk_scanner --check --out-dir pkgs/vulkan/src/raw
```

Build the standalone Wayland, Vulkan, platform, and 2D example binaries under `examples/`:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native examples/hello_window -o /tmp/hello_window
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native examples/hello_vulkan -o /tmp/hello_vulkan
/tmp/hello_vulkan --help
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native examples/hello_platform -o /tmp/hello_platform
/tmp/hello_platform --help
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native examples/hello_2d -o /tmp/hello_2d
/tmp/hello_2d --help
```

## Use from an app

Add a package from this repository to your `stria.toml` with a pinned `git` commit and `subdir`:

```toml
[dependencies]
wayland = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/wayland" }
x11 = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/x11" }
vulkan = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/vulkan" }
audio = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/audio" }
codecs = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/codecs" }
svg = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/svg" }
font = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/font" }
bcn = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/bcn" }
lzma = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/lzma" }
unity = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/unity" }
platform = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/platform" }
stria2d = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/2d" }
ui = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui" }
ui_inspect = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui_inspect" }
dbus = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/dbus" }
stria_ui_dsl = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui_dsl" }
stria_ui_kit = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui_kit" }
stria_ui_storybook = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui_storybook" }
stria_ui_runtime = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/ui_runtime" }
xml = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "pkgs/xml" }
```

Packages that import `stria_vulkan`, `stria_audio`, `stria_platform`, `stria_2d`, `stria_ui_storybook`, or `stria_ui_runtime` also declare `allow_ffi_deps` (for
example `["vulkan", "audio"]`) in `[package]`. The GPU and audio packages use quarantined FFI dispatch
modules (`libvulkan.so.1`, `libpipewire-0.3.so.0`, and ALSA `ioctl` pointers).

To test against a local sibling checkout, pass `--override` on the command line or use a `path` dependency:

```sh
stria check . --override wayland=../stria-pkgs/pkgs/wayland
```

```toml
[dependencies]
wayland = { path = "../stria-pkgs/pkgs/wayland" }
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for pull request rules, commit sign-off, and licensing details.

## License

Library packages, their tests, and the protocol and registry scanners use LGPL-2.1-or-later. Generated Wayland protocol
bindings also include MIT or HPND-sell-variant terms from upstream Wayland XML files. Generated Vulkan bindings also
include MIT terms from the upstream Khronos `vk.xml` registry. Example programs use GPL-3.0-or-later. Configuration
files use CC0-1.0. Full license texts are in `LICENSES/`.
