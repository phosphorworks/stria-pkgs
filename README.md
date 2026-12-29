<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# stria-pkgs

First-party pure-Stria library packages for Linux graphics, windowing, real-time audio and media codecs. Every package
lives as a member of this Stria virtual workspace and builds with zero C runtime wrappers where the OS exposes a native
interface.

## Packages

| Package | Directory | Role |
| --- | --- | --- |
| `stria_codecs` | `stria-codecs/` | Pure-Stria PNG encoder and decoder, `m77` planar codec, WAV, Ogg/Vorbis and FSB5 |
| `stria_wayland` | `stria-wayland/` | Pure-Stria Wayland wire client (`xdg-shell`, seat, input) and Linux `evdev` gamepads |
| `stria_vulkan` | `stria-vulkan/` | Pure-Stria Vulkan 1.2+ loader (`libvulkan.so.1`), dynamic rendering, swapchains and SPIR-V pipelines |
| `stria_audio` | `stria-audio/` | Lock-free `@no_drop_alloc` real-time PCM mixer and Linux ALSA or PipeWire output |

## Build

Run checks and tests across every workspace member with the `stria` compiler:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria check .
STRIA_STD_DIR=../Stria/std ../Stria/build/stria test .
```

## License

Packages and tests are licensed under LGPL-2.1-or-later. Configuration files are licensed under CC0-1.0. Full texts are
in `LICENSES/`.
