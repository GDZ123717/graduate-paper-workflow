#!/usr/bin/env python3
"""Offline regression check: python check_latex_local.py [scratch_directory]."""

import builtins
import json
import socket
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

from PIL import Image

import latex_render as renderer


def check(project: Path) -> None:
    project.mkdir(parents=True, exist_ok=True)
    manifest = project / "formula_manifest.json"
    items = [
        {"id": "loss", "latex": r"\mathcal{L}=\frac{1}{N}\sum_{i=1}^{N}(y_i-\hat{y}_i)^2",
         "color": "#123456"},
        {"id": "inline", "latex": "$E=mc^2$"},
        {"id": "opaque", "latex": "$$x^2+y^2$$", "background": "#FFDD00",
         "color": "#000000", "transparent": False, "dpi": 150},
        {"id": "unsupported", "latex": r"\begin{align}x&=1\end{align}"},
    ]
    manifest.write_text(json.dumps({"items": items}), encoding="utf-8")
    with patch.object(socket.socket, "connect", side_effect=AssertionError("Network used")), \
         patch.object(socket.socket, "connect_ex", side_effect=AssertionError("Network used")), \
         patch.object(socket, "create_connection", side_effect=AssertionError("Network used")), \
         patch.object(renderer, "_request_bytes", side_effect=AssertionError("Network used")), \
         patch.object(renderer.shutil, "which", return_value=None):
        assert renderer.render_manifest(project, manifest) == 2
        saved = json.loads(manifest.read_text(encoding="utf-8"))
        assert saved["renderer"]["providers"] == ["local"]
        assert [x["status"] for x in saved["items"]] == ["Rendered"] * 3 + ["Failed"]
        for item in saved["items"][:3]:
            with Image.open(project / item["file"]) as image:
                assert image.size == (item["pixel_width"], item["pixel_height"])
                assert min(image.size) > 0
                assert item["ratio"] == round(image.width / image.height, 4)
            assert item["provider"] == "local"
        with Image.open(project / "images/loss.png") as image:
            assert image.mode == "RGBA"
            assert image.getchannel("A").getextrema() == (0, 255)
            assert all(p[:3] == (18, 52, 86) for p in image.getdata() if p[3])
        with Image.open(project / "images/opaque.png") as image:
            assert image.convert("RGBA").getchannel("A").getextrema() == (255, 255)
            assert image.convert("RGB").getpixel((0, 0)) == (255, 221, 0)
        assert not (project / "images/unsupported.png").exists()
        original_png = (project / "images/loss.png").read_bytes()
        assert renderer.render_manifest(project, manifest) == 2
        assert (project / "images/loss.png").read_bytes() == original_png

        # Legacy and per-item online choices must fail before sending any data.
        for online_manifest in (
            {"providers": ["codecogs"], "items": [items[0]]},
            {"items": [dict(items[0], provider_chain=["quicklatex"])]},
        ):
            manifest.write_text(json.dumps(online_manifest), encoding="utf-8")
            before = manifest.read_bytes()
            assert renderer.render_manifest(project, manifest, dry_run=True) == 0
            try:
                renderer.render_manifest(project, manifest)
            except RuntimeError as exc:
                assert "--allow-network" in str(exc)
            else:
                raise AssertionError("Online provider accepted without opt-in")
            assert manifest.read_bytes() == before

        manifest.write_text(json.dumps({"providers": ["codecogs"], "items": [items[0]]}),
                            encoding="utf-8")
        with patch.dict(renderer.PROVIDER_RENDERERS, {"codecogs": lambda *args: original_png}):
            assert renderer.render_manifest(project, manifest, allow_network=True) == 0
            assert json.loads(manifest.read_text(encoding="utf-8"))["items"][0]["provider"] == "codecogs"

        original_import = builtins.__import__

        def missing_matplotlib(name, *args, **kwargs):
            if name == "matplotlib":
                raise ImportError("Not installed")
            return original_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=missing_matplotlib):
            try:
                renderer._render_local("x^2", 300, None, None, "block")
            except RuntimeError as exc:
                assert "needs matplotlib" in str(exc)
            else:
                raise AssertionError("Missing local dependency not reported")
    if renderer.shutil.which("latex") and renderer.shutil.which("dvipng"):
        tex_manifest = project / "tex_manifest.json"
        tex_manifest.write_text(json.dumps({"items": [
            {"id": "aligned", "latex": r"\begin{align}E&=mc^2\\F&=ma\end{align}",
             "color": "#123456"},
            dict(items[2], id="tex_opaque"),
            {"id": "invalid", "latex": r"\DefinitelyInvalidPPTCommand"},
        ]}), encoding="utf-8")
        with patch.object(renderer, "_request_bytes", side_effect=AssertionError("Network used")), \
             patch.object(renderer, "_render_mathtext", side_effect=AssertionError("TeX bypassed")):
            assert renderer.render_manifest(project, tex_manifest) == 2
        saved = json.loads(tex_manifest.read_text(encoding="utf-8"))
        assert [item["status"] for item in saved["items"]] == ["Rendered", "Rendered", "Failed"]
        with Image.open(project / "images/aligned.png") as image:
            assert image.mode == "RGBA"
            assert image.getchannel("A").getextrema() == (0, 255)
            assert all(p[:3] == (18, 52, 86) for p in image.getdata() if p[3])
        with Image.open(project / "images/tex_opaque.png") as image:
            assert image.convert("RGB").getpixel((0, 0)) == (255, 221, 0)
        print("PASS: installed LaTeX, aligned equations, colors and syntax failure")
    print("PASS: offline rendering, MathText fallback, manifest and network opt-in")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]).resolve())
    else:
        with tempfile.TemporaryDirectory(prefix="ppt-formula-check-") as scratch:
            check(Path(scratch))
