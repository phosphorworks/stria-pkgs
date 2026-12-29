#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Phosphor Works Team
# SPDX-License-Identifier: LGPL-2.1-or-later

"""Deterministic Wayland XML -> pure Stria protocol binding generator.

Reads canonical Wayland 1.26.0 and wayland-protocols 1.50 XML specifications
and emits modular, strongly-typed Stria modules under src/protocol/{core,xdg,wp,zwp}/.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

STRIA_KEYWORDS = {
    "module", "import", "cimport", "cppimport", "as", "pub", "fn", "struct",
    "table", "enum", "type", "distinct", "trait", "impl", "cap", "capset",
    "const", "test", "overlay", "view", "linear", "cold", "in", "inout",
    "move", "mut", "par", "own", "once", "err", "needs", "fails", "requires",
    "ensures", "let", "var", "if", "else", "match", "for", "independent",
    "loop", "break", "continue", "return", "fail", "defer", "errdefer",
    "with", "scope", "weak_section", "upgrade", "trust", "catch", "and",
    "or", "true", "false", "zeroed", "Self",
}

RESERVED_LOCALS = {
    "conn", "self_id", "parent_ver", "new_id", "w", "start", "r", "msg",
    "p_ver", "interface_name", "interface_tag", "version",
}

# (module_rel, source_root_kind, relative_xml_path, expected_sha256_prefix)
PROTOCOLS: list[tuple[str, str, str, str]] = [
    # Core (wayland 1.26.0)
    ("core", "wayland", "wayland.xml", "cc860987e54f8d85"),
    # XDG shell & desktop (wayland-protocols 1.50)
    ("xdg/shell", "protocols", "stable/xdg-shell/xdg-shell.xml", "8cd3980d0783e1f5"),
    ("xdg/decoration", "protocols", "unstable/xdg-decoration/xdg-decoration-unstable-v1.xml", "68753c4a85a28659"),
    ("xdg/activation", "protocols", "staging/xdg-activation/xdg-activation-v1.xml", "d8418be2d5738d50"),
    ("xdg/toplevel_icon", "protocols", "staging/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml", "5e57a72fa9ccf166"),
    ("xdg/toplevel_tag", "protocols", "staging/xdg-toplevel-tag/xdg-toplevel-tag-v1.xml", "bde3615b434a2373"),
    # WP stable & staging protocols (wayland-protocols 1.50)
    ("wp/viewporter", "protocols", "stable/viewporter/viewporter.xml", "dcb12279a0374630"),
    ("wp/fractional_scale", "protocols", "staging/fractional-scale/fractional-scale-v1.xml", "42945a10487cebe2"),
    ("wp/cursor_shape", "protocols", "staging/cursor-shape/cursor-shape-v1.xml", "bb57d91e53a79dad"),
    ("wp/linux_drm_syncobj", "protocols", "staging/linux-drm-syncobj/linux-drm-syncobj-v1.xml", "5ede41a56eced6aa"),
    ("wp/presentation_time", "protocols", "stable/presentation-time/presentation-time.xml", "0a9e4ee351aada90"),
    ("wp/tearing_control", "protocols", "staging/tearing-control/tearing-control-v1.xml", "846895b4a90ba1dd"),
    ("wp/fifo", "protocols", "staging/fifo/fifo-v1.xml", "0b6c31dfe6bca19b"),
    ("wp/commit_timing", "protocols", "staging/commit-timing/commit-timing-v1.xml", "ff3fcf31d13d44ba"),
    ("wp/pointer_warp", "protocols", "staging/pointer-warp/pointer-warp-v1.xml", "1389e89c68c6f6d2"),
    ("wp/color_management", "protocols", "staging/color-management/color-management-v1.xml", "afa46ce15b135cce"),
    ("wp/alpha_modifier", "protocols", "staging/alpha-modifier/alpha-modifier-v1.xml", "f0b4a43b9e48783f"),
    ("wp/content_type", "protocols", "staging/content-type/content-type-v1.xml", "203d17a26baa2ab4"),
    ("wp/single_pixel_buffer", "protocols", "staging/single-pixel-buffer/single-pixel-buffer-v1.xml", "4c2cc1355b06a2d2"),
    # ZWP protocols (DMA-BUF v6, input, constraints, idle, clipboard, IME)
    ("zwp/linux_dmabuf", "protocols", "stable/linux-dmabuf/linux-dmabuf-v1.xml", "d4feffb8c0a3dbde"),
    ("zwp/relative_pointer", "protocols", "unstable/relative-pointer/relative-pointer-unstable-v1.xml", "ab4930dd3084f732"),
    ("zwp/pointer_constraints", "protocols", "unstable/pointer-constraints/pointer-constraints-unstable-v1.xml", "5c536b05d8d8ac6c"),
    ("zwp/idle_inhibit", "protocols", "unstable/idle-inhibit/idle-inhibit-unstable-v1.xml", "c2ac9f002c6669ca"),
    ("zwp/primary_selection", "protocols", "unstable/primary-selection/primary-selection-unstable-v1.xml", "d568482ba84df6e5"),
    ("zwp/text_input_v3", "protocols", "unstable/text-input/text-input-unstable-v3.xml", "ea0548232f12abea"),
]

COPYRIGHT_LINE_RE = re.compile(r"^Copyright\b", re.IGNORECASE)


def sanitize_ident(name: str, *, is_param: bool = False) -> str:
    if name in STRIA_KEYWORDS or (is_param and name in RESERVED_LOCALS):
        return f"{name}_arg"
    if name and name[0].isdigit():
        return f"n_{name}"
    return name


def to_pascal(snake: str) -> str:
    parts = [p for p in snake.split("_") if p]
    return "".join(p[0].upper() + p[1:] for p in parts)


def to_upper(snake: str) -> str:
    return snake.upper()


def extract_upstream_license_and_copyrights(root: ET.Element) -> tuple[str, list[str]]:
    c = root.find("copyright")
    ctext = (c.text or "") if c is not None else ""
    norm = " ".join(ctext.split())
    if (
        "Permission to use, copy, modify, distribute, and sell" in norm
        or "without specific, written prior permission" in norm
    ):
        upstream_lic = "HPND-sell-variant"
    elif "Permission is hereby granted, free of charge" in norm:
        upstream_lic = "MIT"
    else:
        raise ValueError(f"Unrecognized upstream license text in protocol '{root.attrib.get('name', '?')}'")
    holders: list[str] = []
    for raw_line in ctext.splitlines():
        line = " ".join(raw_line.strip().split())
        if not line:
            continue
        if COPYRIGHT_LINE_RE.match(line):
            cleaned = re.sub(r"^Copyright\s*(?:©|\(c\))?\s*", "", line, flags=re.IGNORECASE).strip()
            if cleaned:
                holders.append(cleaned)
    return upstream_lic, holders


def collect_enum_signedness(roots: list[ET.Element]) -> dict[tuple[str, str], str]:
    ref_types: dict[tuple[str, str], set[str]] = {}
    for root in roots:
        for iface in root.findall("interface"):
            iname = iface.attrib["name"]
            for msg in iface.findall("request") + iface.findall("event"):
                for arg in msg.findall("arg"):
                    en = arg.attrib.get("enum")
                    if en:
                        if "." in en:
                            ti, te = en.split(".", 1)
                        else:
                            ti, te = iname, en
                        ref_types.setdefault((ti, te), set()).add(arg.attrib["type"])

    signedness: dict[tuple[str, str], str] = {}
    for root in roots:
        for iface in root.findall("interface"):
            iname = iface.attrib["name"]
            for en in iface.findall("enum"):
                en_name = en.attrib["name"]
                vals = [int(entry.attrib["value"].strip(), 0) for entry in en.findall("entry")]
                has_neg = any(v < 0 for v in vals)
                key = (iname, en_name)
                if has_neg or ref_types.get(key) == {"int"}:
                    signedness[key] = "i32"
                else:
                    signedness[key] = "u32"
    return signedness


def format_enum_val(raw: str, ty: str) -> str:
    raw = raw.strip()
    val = int(raw, 0)
    if ty == "i32":
        if val < -(1 << 31) or val > (1 << 31) - 1:
            raise ValueError(f"Enum value {raw} out of i32 range")
        return f"{val}i32"
    if val < 0 or val > (1 << 32) - 1:
        raise ValueError(f"Enum value {raw} out of u32 range")
    return f"0x{val:X}u32" if raw.startswith(("0x", "0X")) else f"{val}u32"


def req_arg_stria_type(arg: ET.Element) -> str:
    t = arg.attrib["type"]
    allow_null = arg.attrib.get("allow-null") == "true"
    if t == "int":
        return "i32"
    if t == "uint":
        return "u32"
    if t == "fixed":
        return "wt.Fixed"
    if t == "object":
        return "u32"
    if t == "string":
        return "Option[Str]" if allow_null else "Str"
    if t == "array":
        return "view [u8]"
    if t == "fd":
        return "i32"
    raise ValueError(f"Unsupported req arg type: {t}")


def evt_field_stria_type(arg: ET.Element) -> str:
    t = arg.attrib["type"]
    allow_null = arg.attrib.get("allow-null") == "true"
    if t == "int":
        return "i32"
    if t == "uint":
        return "u32"
    if t == "fixed":
        return "wt.Fixed"
    if t in ("object", "new_id"):
        return "u32"
    if t == "string":
        return "Option[String]" if allow_null else "String"
    if t == "array":
        return "Vec[u8]"
    if t == "fd":
        return "i32"
    raise ValueError(f"Unsupported evt arg type: {t}")


def iface_tag_expr(iface_name: str | None, known_ifaces: set[str]) -> str:
    if iface_name and iface_name in known_ifaces:
        return f"wt.IFACE_{iface_name.upper()}"
    return "wt.IFACE_UNKNOWN"


def generate_module(
    mod_rel: str,
    xml_name: str,
    root: ET.Element,
    known_ifaces: set[str],
    enum_signedness: dict[tuple[str, str], str],
) -> str:
    proto_name = root.attrib["name"]
    upstream_lic, upstream_holders = extract_upstream_license_and_copyrights(root)

    body: list[str] = []
    has_any_events = False

    interfaces = root.findall("interface")
    for iface in interfaces:
        iname = iface.attrib["name"]
        iver = int(iface.attrib["version"])
        iupper = to_upper(iname)
        ipascal = to_pascal(iname)

        body.append("// ============================================================================")
        body.append(f"// Interface: {iname} (v{iver})")
        body.append("// ============================================================================")
        body.append("")
        body.append(f'pub const {iupper}_INTERFACE: Str = "{iname}"')
        body.append(f"pub const {iupper}_VERSION: u32 = {iver}u32")

        requests = iface.findall("request")
        events = iface.findall("event")
        enums = iface.findall("enum")
        if events:
            has_any_events = True

        for op, req in enumerate(requests):
            rname = req.attrib["name"]
            rsince = int(req.attrib.get("since", "1"))
            body.append(f"pub const {iupper}_REQ_{to_upper(rname)}: u16 = {op}u16")
            if rsince > 1:
                body.append(f"pub const {iupper}_REQ_{to_upper(rname)}_SINCE: u32 = {rsince}u32")
        for op, evt in enumerate(events):
            ename = evt.attrib["name"]
            esince = int(evt.attrib.get("since", "1"))
            body.append(f"pub const {iupper}_EVT_{to_upper(ename)}: u16 = {op}u16")
            if esince > 1:
                body.append(f"pub const {iupper}_EVT_{to_upper(ename)}_SINCE: u32 = {esince}u32")

        for en in enums:
            en_name = en.attrib["name"]
            en_upper = to_upper(en_name)
            ty = enum_signedness.get((iname, en_name), "u32")
            for entry in en.findall("entry"):
                entry_name = entry.attrib["name"]
                lit = format_enum_val(entry.attrib["value"], ty)
                body.append(f"pub const {iupper}_{en_upper}_{to_upper(entry_name)}: {ty} = {lit}")
        body.append("")

        for op, req in enumerate(requests):
            rname = req.attrib["name"]
            rsince = int(req.attrib.get("since", "1"))
            fn_name = f"{iname}_{rname}"
            is_destructor = req.attrib.get("type") == "destructor"
            args = req.findall("arg")

            new_id_args = [a for a in args if a.attrib["type"] == "new_id"]
            if len(new_id_args) > 1:
                raise ValueError(f"Request {fn_name} has multiple new_id arguments")
            has_typed_new_id = len(new_id_args) == 1 and "interface" in new_id_args[0].attrib
            has_untyped_new_id = len(new_id_args) == 1 and "interface" not in new_id_args[0].attrib

            params: list[str] = ["inout conn: conn_mod.Connection", "self_id: u32"]
            for a in args:
                t = a.attrib["type"]
                aname = sanitize_ident(a.attrib["name"], is_param=True)
                if t == "new_id":
                    if "interface" in a.attrib:
                        continue
                    params.append("interface_name: Str")
                    params.append("interface_tag: u32")
                    params.append("version: u32")
                else:
                    params.append(f"{aname}: {req_arg_stria_type(a)}")

            ret_str = " -> u32" if (has_typed_new_id or has_untyped_new_id) else ""
            body.append(f"pub fn {fn_name}(")
            for p in params:
                body.append(f"    {p},")
            body.append(f"){ret_str} needs Alloc fails conn_mod.ConnError {{")

            if has_typed_new_id:
                target_iface = new_id_args[0].attrib["interface"]
                tag_expr = iface_tag_expr(target_iface, known_ifaces)
                body.append(f"    let parent_ver = conn_mod.Connection.check_request_target(in conn, self_id, {rsince}u32)?")
                body.append(f"    let new_id = conn_mod.Connection.alloc_id(inout conn, {tag_expr}, parent_ver)?")
            elif has_untyped_new_id:
                body.append(f"    let _ = conn_mod.Connection.check_request_target(in conn, self_id, {rsince}u32)?")
                body.append("    if version == 0u32 {")
                body.append("        fail conn_mod.ConnError.Wire(wt.WireError.InvalidVersion)")
                body.append("    }")
                body.append("    let new_id = conn_mod.Connection.alloc_id(inout conn, interface_tag, version)?")
            else:
                body.append(f"    let _ = conn_mod.Connection.check_request_target(in conn, self_id, {rsince}u32)?")

            body.append("    var w = wc.MsgWriter.new()")
            body.append(f"    let start = wc.MsgWriter.begin(inout w, self_id, {iupper}_REQ_{to_upper(rname)})")
            for a in args:
                t = a.attrib["type"]
                aname = sanitize_ident(a.attrib["name"], is_param=True)
                allow_null = a.attrib.get("allow-null") == "true"
                if t == "int":
                    body.append(f"    wc.MsgWriter.put_i32(inout w, {aname})")
                elif t == "uint":
                    body.append(f"    wc.MsgWriter.put_u32(inout w, {aname})")
                elif t == "fixed":
                    body.append(f"    wc.MsgWriter.put_fixed(inout w, {aname})")
                elif t == "object":
                    body.append(f"    wc.MsgWriter.put_object(inout w, {aname})")
                elif t == "string":
                    if allow_null:
                        body.append(f"    wc.MsgWriter.put_opt_str(inout w, {aname})")
                    else:
                        body.append(f"    wc.MsgWriter.put_str(inout w, {aname})")
                elif t == "array":
                    body.append(f"    wc.MsgWriter.put_array(inout w, {aname})")
                elif t == "fd":
                    body.append(f"    wc.MsgWriter.put_fd(inout w, {aname})")
                elif t == "new_id":
                    if "interface" in a.attrib:
                        body.append("    wc.MsgWriter.put_new_id(inout w, new_id)")
                    else:
                        body.append("    wc.MsgWriter.put_new_id_untyped(inout w, interface_name, version, new_id)")

            if has_typed_new_id or has_untyped_new_id:
                body.append(f"    wc.MsgWriter.finish(inout w, start, self_id, {iupper}_REQ_{to_upper(rname)}) catch |e| {{")
                body.append("        conn_mod.Connection.rollback_id(inout conn, new_id)")
                body.append("        fail conn_mod.ConnError.Wire(e)")
                body.append("    }")
                body.append("    conn_mod.Connection.send_writer(inout conn, in w) catch |e| {")
                body.append("        conn_mod.Connection.rollback_id(inout conn, new_id)")
                body.append("        fail e")
                body.append("    }")
            else:
                body.append(f"    wc.MsgWriter.finish(inout w, start, self_id, {iupper}_REQ_{to_upper(rname)}) catch |e| {{")
                body.append("        fail conn_mod.ConnError.Wire(e)")
                body.append("    }")
                body.append("    conn_mod.Connection.send_writer(inout conn, in w)?")

            if is_destructor:
                body.append("    conn_mod.Connection.mark_destroyed(inout conn, self_id)")
            if fn_name == "wl_fixes_destroy_registry":
                body.append("    conn_mod.Connection.mark_destroyed(inout conn, registry)")
                body.append("    conn_mod.Connection.clear_registry_id(inout conn, registry)")
            if has_typed_new_id or has_untyped_new_id:
                body.append("    new_id")
            body.append("}")
            body.append("")

        if events:
            for evt in events:
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                args = evt.findall("arg")
                if args:
                    body.append(f"pub struct {ipascal}{epascal}Event {{")
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        body.append(f"    {fname}: {evt_field_stria_type(a)},")
                    body.append("}")
                    body.append("")

            body.append(f"pub enum {ipascal}Event {{")
            for evt in events:
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                args = evt.findall("arg")
                if args:
                    body.append(f"    {epascal}({ipascal}{epascal}Event),")
                else:
                    body.append(f"    {epascal},")
            body.append("}")
            body.append("")

            body.append(f"pub fn {iname}_decode_event(")
            body.append("    inout conn: conn_mod.Connection,")
            body.append("    in msg: tr.RawMessage,")
            body.append(f") -> {ipascal}Event needs Alloc fails conn_mod.ConnError {{")
            body.append("    var r = wc.MsgReader.new(Vec.as_slice(msg.payload))")
            for op, evt in enumerate(events):
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                is_evt_destructor = evt.attrib.get("type") == "destructor"
                args = evt.findall("arg")
                cond = "if" if op == 0 else "} else if"
                body.append(f"    {cond} msg.opcode == {iupper}_EVT_{to_upper(ename)} {{")
                if not args:
                    body.append("        wc.MsgReader.assert_consumed(in r) catch |e| { fail conn_mod.ConnError.Wire(e) }")
                    if is_evt_destructor:
                        body.append("        conn_mod.Connection.mark_destroyed(inout conn, msg.object_id)")
                    body.append(f"        return {ipascal}Event.{epascal}")
                else:
                    deferred_new_ids: list[tuple[str, str]] = []
                    deferred_fds: list[str] = []
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        t = a.attrib["type"]
                        allow_null = a.attrib.get("allow-null") == "true"
                        if t == "int":
                            body.append(f"        let f_{fname} = wc.MsgReader.get_i32(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "uint":
                            body.append(f"        let f_{fname} = wc.MsgReader.get_u32(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "fixed":
                            body.append(f"        let f_{fname} = wc.MsgReader.get_fixed(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "object":
                            body.append(f"        let f_{fname} = wc.MsgReader.get_object(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "new_id":
                            target_iface = a.attrib.get("interface")
                            tag_expr = iface_tag_expr(target_iface, known_ifaces)
                            body.append(f"        let f_{fname} = wc.MsgReader.get_new_id(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                            body.append(f"        if f_{fname} < wt.SERVER_ID_MIN {{")
                            body.append("            fail conn_mod.ConnError.Wire(wt.WireError.InvalidObjectId)")
                            body.append("        }")
                            deferred_new_ids.append((f"f_{fname}", tag_expr))
                        elif t == "string":
                            if allow_null:
                                body.append(f"        let f_{fname} = wc.MsgReader.get_opt_str(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                            else:
                                body.append(f"        let f_{fname} = wc.MsgReader.get_str(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "array":
                            body.append(f"        let f_{fname} = wc.MsgReader.get_array(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "fd":
                            deferred_fds.append(f"f_{fname}")
                    body.append("        wc.MsgReader.assert_consumed(in r) catch |e| { fail conn_mod.ConnError.Wire(e) }")
                    for fd_var in deferred_fds:
                        body.append(f"        let {fd_var} = conn_mod.Connection.pop_fd(inout conn)?")
                    if deferred_new_ids:
                        body.append("        let p_ver = match conn_mod.Connection.lookup_object(in conn, msg.object_id) {")
                        body.append("            .Some(e) => e.version,")
                        body.append("            .None => 1u32,")
                        body.append("        }")
                        for var_name, tag_expr in deferred_new_ids:
                            body.append(f"        conn_mod.Connection.register_server_id(inout conn, {var_name}, {tag_expr}, p_ver)?")
                    if is_evt_destructor:
                        body.append("        conn_mod.Connection.mark_destroyed(inout conn, msg.object_id)")
                    body.append(f"        return {ipascal}Event.{epascal}({ipascal}{epascal}Event.{{")
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        t = a.attrib["type"]
                        needs_move = t in ("string", "array")
                        val_expr = f"move f_{fname}" if needs_move else f"f_{fname}"
                        body.append(f"            {fname}: {val_expr},")
                    body.append("        })")
            body.append("    }")
            body.append("    let _ = r.pos")
            body.append("    fail conn_mod.ConnError.Wire(wt.WireError.UnknownOpcode)")
            body.append("}")
            body.append("")

    body_text = "\n".join(body)
    needs_wt = "wt." in body_text

    out: list[str] = []
    # REUSE-IgnoreStart
    out.append("// SPDX-FileCopyrightText: 2026 Phosphor Works Team")
    for holder in upstream_holders:
        out.append(f"// SPDX-FileCopyrightText: {holder}")
    out.append(f"// SPDX-License-Identifier: LGPL-2.1-or-later AND {upstream_lic}")
    # REUSE-IgnoreEnd
    out.append("")
    out.append(f"// Generated from canonical Wayland XML: {xml_name} (protocol '{proto_name}').")
    out.append("// Do not edit by hand; regenerate via tools/gen_protocols.py.")
    out.append("")
    out.append(f"module protocol/{mod_rel}")
    out.append("")
    out.append("import net/connection as conn_mod")
    if has_any_events:
        out.append("import net/transport as tr")
    out.append("import wire/codec as wc")
    if needs_wt:
        out.append("import wire/types as wt")
    out.append("")

    return "\n".join(out) + "\n" + body_text.rstrip("\n") + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate pure-Stria Wayland protocol bindings from XML.")
    parser.add_argument("--wayland-dir", type=Path, default=Path("/usr/share/wayland"), help="Directory containing wayland.xml")
    parser.add_argument(
        "--wayland-protocols-dir",
        type=Path,
        default=Path("/usr/share/wayland-protocols"),
        help="Directory containing wayland-protocols XML specs",
    )
    parser.add_argument("--check", action="store_true", help="Verify generated files match disk without writing")
    parser.add_argument(
        "--no-verify-hashes",
        action="store_true",
        help="Skip expected SHA-256 verification of upstream Wayland XML files",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    proto_dir = repo_root / "src" / "protocol"

    parsed: list[tuple[str, str, ET.Element]] = []
    known_ifaces: set[str] = set()
    for mod_rel, kind, rel_xml, expected_hash in PROTOCOLS:
        base = args.wayland_dir if kind == "wayland" else args.wayland_protocols_dir
        xml_path = base / rel_xml
        if not xml_path.exists():
            print(f"error: missing Wayland XML: {xml_path}", file=sys.stderr)
            return 1
        raw_bytes = xml_path.read_bytes()
        actual_hash = hashlib.sha256(raw_bytes).hexdigest()[:16]
        if not args.no_verify_hashes and actual_hash != expected_hash:
            print(
                f"error: XML hash mismatch for {xml_path}: expected {expected_hash}, got {actual_hash} "
                f"(pass --no-verify-hashes when upgrading XML specs)",
                file=sys.stderr,
            )
            return 1
        try:
            root = ET.fromstring(raw_bytes)
        except ET.ParseError as exc:
            print(f"error: failed to parse {xml_path}: {exc}", file=sys.stderr)
            return 1
        if root.tag != "protocol" or "name" not in root.attrib:
            print(f"error: invalid Wayland protocol root in {xml_path}", file=sys.stderr)
            return 1
        for iface in root.findall("interface"):
            known_ifaces.add(iface.attrib["name"])
        parsed.append((mod_rel, xml_path.name, root))

    enum_signedness = collect_enum_signedness([r for _, _, r in parsed])

    total_ifaces = 0
    total_reqs = 0
    total_evts = 0
    mismatches = 0
    for mod_rel, xml_name, root in parsed:
        ifaces = root.findall("interface")
        total_ifaces += len(ifaces)
        total_reqs += sum(len(i.findall("request")) for i in ifaces)
        total_evts += sum(len(i.findall("event")) for i in ifaces)

        code = generate_module(mod_rel, xml_name, root, known_ifaces, enum_signedness)
        out_path = proto_dir / f"{mod_rel}.stria"
        if args.check:
            existing = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
            if existing != code:
                mismatches += 1
                print(f"drift: {out_path.relative_to(repo_root)}", file=sys.stderr)
                diff = list(
                    difflib.unified_diff(
                        existing.splitlines(),
                        code.splitlines(),
                        fromfile=f"a/{out_path.relative_to(repo_root)}",
                        tofile=f"b/{out_path.relative_to(repo_root)}",
                        lineterm="",
                    )
                )
                for line in diff[:40]:
                    print(line, file=sys.stderr)
        else:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(code, encoding="utf-8")
            print(f"generated {out_path.relative_to(repo_root)} ({len(ifaces)} interfaces, {len(code.splitlines())} lines)")

    if args.check:
        if mismatches > 0:
            print(f"FAIL: {mismatches} protocol file(s) out of date", file=sys.stderr)
            return 1
        print(f"OK: {len(parsed)} protocols ({total_ifaces} interfaces, {total_reqs} requests, {total_evts} events) up to date")
        return 0

    print(f"TOTAL: {len(parsed)} protocols, {total_ifaces} interfaces, {total_reqs} requests, {total_evts} events")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
