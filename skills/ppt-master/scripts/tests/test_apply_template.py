#!/usr/bin/env python3
"""Tests for apply_template.py against the bundled template library."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from apply_template import (  # noqa: E402
    ApplyTemplateError,
    _receipt,
    apply_templates,
)

TEMPLATES = SCRIPTS_DIR.parent / "templates"
STYLE_ROOT = TEMPLATES / "styles" / "incident-postmortem"
BRAND_ROOT = TEMPLATES / "brands" / "中国电信"
LAYOUT_ROOT = TEMPLATES / "layouts" / "presentation_core"
DECK_ROOT = TEMPLATES / "decks" / "中国电信"


class ApplyTemplateTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.project = self.tmp / "proj"
        (self.project / "templates").mkdir(parents=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _apply(self, *roots: Path | str, **kwargs):
        kwargs.setdefault("validate", False)
        return apply_templates(self.project, [str(root) for root in roots], **kwargs)

    def test_library_style_installs_one_qualified_spec_with_provenance(self) -> None:
        plan = self._apply(STYLE_ROOT, validate=True)
        installed = self.project / "templates" / "design_spec.style.incident-postmortem.md"
        self.assertTrue(installed.is_file())
        text = installed.read_text(encoding="utf-8")
        h1 = text.index("# Incident Postmortem")
        self.assertIn(
            "\n\n> **Installed from**: `skills/ppt-master/templates/styles/"
            "incident-postmortem/` (library)\n",
            text[h1:],
        )
        self.assertEqual(text.count("**Installed from**"), 1)
        self.assertEqual(sorted(p.name for p in self.project.iterdir()), ["template_install.json", "templates"])
        receipt = _receipt(plan)
        self.assertIn("sources=library", receipt)
        self.assertIn("kinds=style", receipt)
        self.assertIn("direction:style", receipt)
        self.assertIn("structure:free-design", receipt)
        self.assertIn("active_roster=none", receipt)
        self.assertIn("install=copied", receipt)

    def test_rerun_is_idempotent(self) -> None:
        self._apply(STYLE_ROOT)
        plan = self._apply(STYLE_ROOT)
        self.assertEqual([m.status for m in plan.mappings], ["identical"])

    def test_brand_assets_travel_with_the_spec(self) -> None:
        plan = self._apply(BRAND_ROOT, STYLE_ROOT)
        self.assertTrue((self.project / "images" / "logo.png").is_file())
        self.assertTrue(
            (self.project / "templates" / "design_spec.brand.中国电信.md").is_file()
        )
        self.assertIn("identity:brand", _receipt(plan))

    def test_layout_owns_structure_over_deck(self) -> None:
        plan = self._apply(LAYOUT_ROOT, DECK_ROOT)
        svgs = sorted(p.name for p in (self.project / "templates").glob("*.svg"))
        layout_svgs = sorted(p.name for p in (LAYOUT_ROOT / "templates").glob("*.svg"))
        self.assertEqual(svgs, layout_svgs)
        self.assertFalse((self.project / "templates" / "01_cover.svg").exists())
        self.assertTrue((self.project / "images" / "logo.png").is_file())
        receipt = _receipt(plan)
        self.assertIn("structure:layout", receipt)
        self.assertIn("application_context:deck", receipt)
        self.assertIn("active_roster=layout:", receipt)
        self.assertIn(
            "installed_specs=design_spec.layout.presentation_core.md,"
            "design_spec.deck.中国电信.md",
            receipt,
        )

    def test_deck_alone_installs_its_roster(self) -> None:
        self._apply(DECK_ROOT)
        self.assertTrue((self.project / "templates" / "01_cover.svg").is_file())
        spec = self.project / "templates" / "design_spec.deck.中国电信.md"
        self.assertIn("(library)", spec.read_text(encoding="utf-8"))

    def test_altavista_reuses_one_body_layout_with_project_theme(self) -> None:
        deck = TEMPLATES / "decks" / "altavista"
        self._apply(deck, TEMPLATES / "styles" / "mbb-consulting")
        pages = self.project / "svg_output"
        pages.mkdir()
        body = (self.project / "templates" / "007_chapter.svg").read_text(encoding="utf-8")
        shapes = ('<rect x="120" y="240" width="90" height="60"/>', '<circle cx="180" cy="280" r="30"/>')
        for number, shape in enumerate(shapes, 1):
            content = f'<g id="figure" data-pptx-bounds="100 200 200 200">{shape}</g>'
            page = pages / f"{number:02}_body.svg"
            page.write_text(body.replace("</svg>", content + "</svg>"), encoding="utf-8")
        (self.project / "spec_lock.md").write_text(
            "## canvas\n- viewBox: 0 0 1280 720\n## communication\n- primary_language: ja\n"
            "## typography\n- font_family: Arial\n- title: 33\n- body: 21\n## colors\n- primary: #123456\n"
            "## pptx_structure\n- mode: structured\n- template_reuse_scope: layout\n- template_adherence: strict\n"
            "## page_layouts\n- P01: 007_chapter\n- P02: 007_chapter\n## pptx_masters\n- master_01: AltaVista\n"
            "## pptx_layouts\n- layout_07: master_01 | 本文 1　白地と横組み ／ 標準 | P01\n"
            "## page_pptx_layouts\n- P01: layout_07\n- P02: layout_07\n", encoding="utf-8",
        )
        output = self.project / "result.pptx"
        for args in (
            [SCRIPTS_DIR / "svg_quality_checker.py", self.project, "--canonical-authoring", "--json"],
            [SCRIPTS_DIR / "svg_to_pptx.py", self.project, "-o", output],
        ):
            result = subprocess.run([sys.executable, *args], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(output) as archive:
            layouts = [n for n in archive.namelist() if n.startswith("ppt/slideLayouts/slideLayout")]
            self.assertEqual(len(layouts), 27)
            self.assertEqual(
                len([n for n in archive.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]), 2,
            )
            theme = ET.fromstring(archive.read("ppt/theme/theme1.xml"))
            self.assertEqual(theme.find(".//{*}accent1/{*}srgbClr").get("val"), "123456")

    def test_altavista_quick_export_offers_every_layout(self) -> None:
        self._apply(TEMPLATES / "decks" / "altavista")
        pages = self.project / "svg_output"
        pages.mkdir()
        for number, name in enumerate(("001_cover", "007_chapter"), 1):
            svg = (self.project / "templates" / f"{name}.svg").read_text(encoding="utf-8")
            page = pages / f"{number:02}_{name[4:]}.svg"
            page.write_text(svg.replace("<svg ", '<svg lang="ja" ', 1), encoding="utf-8")
        output = self.project / "result.pptx"
        for args in (
            ["svg_quality_checker.py", self.project, "--quick-generate", "--canonical-authoring", "--receipt", "json"],
            ["svg_to_pptx.py", self.project, "--quick-generate", "-o", output],
        ):
            result = subprocess.run(
                [sys.executable, SCRIPTS_DIR / args[0], *args[1:]], capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(output) as archive:
            names = archive.namelist()
            layouts = [ET.fromstring(archive.read(n)) for n in names if n.startswith("ppt/slideLayouts/slideLayout")]
        self.assertEqual(len([n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]), 2)
        self.assertEqual(len(layouts), 27)
        numbered = [root for root in layouts if root.find(".//{*}fld[@type='slidenum']") is not None]
        self.assertEqual(len(numbered), 22)

    def test_duplicate_kind_is_rejected_before_writing(self) -> None:
        with self.assertRaises(ApplyTemplateError) as ctx:
            self._apply(STYLE_ROOT, TEMPLATES / "styles" / "consulting-decision")
        self.assertIn("one root per kind", str(ctx.exception))
        self.assertEqual(list((self.project / "templates").iterdir()), [])

    def test_destination_collision_is_rejected_before_writing(self) -> None:
        images = self.project / "images"
        images.mkdir()
        (images / "logo.png").write_bytes(b"not the same logo")
        with self.assertRaises(ApplyTemplateError) as ctx:
            self._apply(BRAND_ROOT)
        self.assertIn("destination collision", str(ctx.exception))
        self.assertFalse(
            (self.project / "templates" / "design_spec.brand.中国电信.md").exists()
        )

    def test_explicit_root_keeps_its_path_as_provenance(self) -> None:
        explicit = self.tmp / "my_style"
        shutil.copytree(STYLE_ROOT, explicit)
        plan = self._apply(explicit)
        spec = self.project / "templates" / "design_spec.style.incident-postmortem.md"
        self.assertIn(
            f"> **Installed from**: `{explicit.resolve()}/` (explicit)",
            spec.read_text(encoding="utf-8"),
        )
        self.assertIn("sources=explicit", _receipt(plan))

    def test_inner_templates_directory_is_refused(self) -> None:
        with self.assertRaises(ApplyTemplateError) as ctx:
            self._apply(STYLE_ROOT / "templates")
        self.assertIn("workspace root", str(ctx.exception))

    def test_dry_run_writes_nothing(self) -> None:
        plan = self._apply(BRAND_ROOT, dry_run=True)
        self.assertEqual(len(plan.mappings), 2)
        self.assertEqual(list((self.project / "templates").iterdir()), [])
        self.assertFalse((self.project / "images").exists())

    def test_in_place_deck_roster_is_replaced_by_selected_layout(self) -> None:
        # The project already consumed a Deck in place; a Layout then owns structure.
        self._apply(DECK_ROOT)
        plan = self._apply(self.project, LAYOUT_ROOT)
        self.assertFalse((self.project / "templates" / "01_cover.svg").exists())
        self.assertTrue((self.project / "templates" / "01_title_slide.svg").is_file())
        self.assertTrue(
            (self.project / "templates" / "design_spec.deck.中国电信.md").is_file()
        )
        self.assertIn("structure:layout", _receipt(plan))
        self.assertIn("install=copied", _receipt(plan))


if __name__ == "__main__":
    unittest.main()
