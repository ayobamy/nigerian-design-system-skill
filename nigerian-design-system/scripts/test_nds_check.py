"""Behaviour tests for nds_check.py. Run: python3 -m unittest -v test_nds_check (from scripts/)."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location("nds_check", Path(__file__).resolve().parent / "nds_check.py")
nds_check = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(nds_check)

GOOD_PAGE = """<!doctype html>
<html lang="en"><head>
<link rel="stylesheet" href="/assets/nds/nds.css">
<style>.intro { color: var(--nds-color-text-secondary); margin: var(--nds-spacing-200); }</style>
</head>
<body>
  <a class="nds-skip-link" href="#main">Skip to main content</a>
  <section class="nds-banner nds-banner--official" aria-label="Official website">
    <a class="nds-link" href="/how-you-know">How you know</a>
  </section>
  <header class="nds-header" role="banner"></header>
  <main id="main">
    <h1>Apply for a passport</h1>
    <p class="intro">The fee is ₦25,000.</p>
    <h2>Before you start</h2>
    <img src="/img/x.png" alt="">
    <button class="nds-button nds-button--primary">Start your application</button>
  </main>
</body></html>
"""


@dataclass
class Result:
    code: int
    findings: list


def run(files: dict, *args) -> Result:
    """Write files into a temp site, run the checker, return its exit code and findings."""
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for name, content in files.items():
            p = root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                p.write_bytes(content)
            else:
                p.write_text(content, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = nds_check.main(["--json", *args, str(root)])
        data = json.loads(out.getvalue()) if out.getvalue().strip() else {"findings": []}
        return Result(code, data["findings"])


def rules(findings, level=None):
    return {f["rule"] for f in findings if level is None or f["level"] == level}


ASSETS = {"assets/nds/nds.css": "/* nds */", "img/x.png": b"\x89PNG"}


class GoodPage(unittest.TestCase):
    def test_compliant_page_passes_with_no_findings(self):
        r = run({"index.html": GOOD_PAGE, **ASSETS})
        self.assertEqual(r.code, 0, r.findings)
        self.assertEqual(r.findings, [])


class PageRules(unittest.TestCase):
    def test_missing_official_banner_is_an_error(self):
        page = GOOD_PAGE.replace("nds-banner--official", "nds-banner--site-wide")
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.code, 1)
        self.assertIn("official-banner", rules(r.findings, "error"))

    def test_missing_skip_link_is_an_error(self):
        page = GOOD_PAGE.replace('<a class="nds-skip-link" href="#main">Skip to main content</a>', "")
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.code, 1)
        self.assertIn("skip-link", rules(r.findings, "error"))

    def test_skip_link_with_other_class_counts_but_warns(self):
        page = GOOD_PAGE.replace('class="nds-skip-link" href="#main"', 'class="site-skip" href="#main"')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.code, 0, r.findings)
        self.assertIn("skip-link-class", rules(r.findings, "warn"))

    def test_skip_link_recognised_by_its_text(self):
        page = GOOD_PAGE.replace('class="nds-skip-link" href="#main"', 'href="#main"')
        r = run({"index.html": page, **ASSETS})
        self.assertNotIn("skip-link", rules(r.findings))
        self.assertIn("skip-link-class", rules(r.findings, "warn"))

    def test_ordinary_fragment_link_is_not_a_skip_link(self):
        page = GOOD_PAGE.replace('<a class="nds-skip-link" href="#main">Skip to main content</a>',
                                 '<a href="#main">Fees</a>')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("skip-link", rules(r.findings, "error"))

    def test_skip_link_to_missing_id_is_an_error(self):
        page = GOOD_PAGE.replace('<main id="main">', "<main>")
        r = run({"index.html": page, **ASSETS})
        self.assertIn("skip-link-target", rules(r.findings, "error"))

    def test_second_h1_is_an_error_and_skipped_level_a_warning(self):
        page = GOOD_PAGE.replace("<h2>Before you start</h2>", "<h1>Again</h1><h3>Deep</h3>")
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.code, 1)
        self.assertIn("multiple-h1", rules(r.findings, "error"))
        self.assertIn("heading-skip", rules(r.findings, "warn"))

    def test_img_without_alt_is_an_error(self):
        page = GOOD_PAGE.replace('alt=""', "")
        r = run({"index.html": page, **ASSETS})
        self.assertIn("img-alt", rules(r.findings, "error"))

    def test_two_primary_buttons_warn(self):
        page = GOOD_PAGE.replace("</main>", '<button class="nds-button nds-button--primary">Also</button></main>')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.code, 0)
        self.assertIn("multiple-primary", rules(r.findings, "warn"))

    def test_page_over_budget_is_an_error(self):
        big = dict(ASSETS, **{"img/x.png": b"0" * (701 * 1024)})
        r = run({"index.html": GOOD_PAGE, **big})
        self.assertEqual(r.code, 1)
        self.assertIn("page-weight", rules(r.findings, "error"))

    def test_budget_flag_is_respected(self):
        site = dict(ASSETS, **{"img/x.png": b"0" * 2048})
        default = run({"index.html": GOOD_PAGE, **site})
        self.assertNotIn("page-weight", rules(default.findings))
        tight = run({"index.html": GOOD_PAGE, **site}, "--max-kb", "1")
        self.assertIn("page-weight", rules(tight.findings, "error"))

    def test_assets_missing_on_disk_are_reported_not_silently_ignored(self):
        r = run({"index.html": GOOD_PAGE})
        self.assertIn("page-weight-unmeasured", rules(r.findings, "warn"))

    def test_fragment_without_body_skips_page_level_rules(self):
        r = run({"part.html": "<div><h2>Fees</h2><p>₦5,000</p></div>"})
        self.assertEqual(r.code, 0)
        self.assertFalse(rules(r.findings) & {"official-banner", "skip-link", "page-weight"})


class TokenRules(unittest.TestCase):
    def test_raw_hex_in_css_file_is_an_error_with_line_number(self):
        r = run({"site.css": ".a {\n  color: #007345;\n}\n"})
        self.assertEqual(r.code, 1)
        hit = [x for x in r.findings if x["rule"] == "raw-colour"]
        self.assertEqual(hit[0]["line"], 2)

    def test_rgb_in_inline_style_is_an_error(self):
        page = GOOD_PAGE.replace('<p class="intro">', '<p style="color: rgb(0,0,0)">')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("raw-colour", rules(r.findings, "error"))

    def test_var_fallback_is_only_a_warning(self):
        r = run({"site.css": ".a { color: var(--nds-color-text-primary, #171717); }"})
        self.assertEqual(r.code, 0)
        self.assertIn("raw-colour-fallback", rules(r.findings, "warn"))

    def test_colours_in_comments_are_ignored(self):
        r = run({"site.css": "/* brand green is #007345 */\n.a { color: var(--nds-color-text-primary); }"})
        self.assertEqual((r.code, r.findings), (0, []))

    def test_px_font_size_italic_and_justify_warn(self):
        r = run({"site.css": ".a { font-size: 15px; font-style: italic; text-align: justify; }"})
        self.assertTrue({"px-font-size", "italic", "justify"} <= rules(r.findings, "warn"))

    def test_google_fonts_is_an_error(self):
        page = GOOD_PAGE.replace("</head>", '<link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet"></head>')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("google-fonts", rules(r.findings, "error"))


class ContentRules(unittest.TestCase):
    def test_wrong_naira_formats_warn(self):
        for bad in ("N5,000", "NGN 5,000", "NGN5000", "₦ 5,000"):
            with self.subTest(bad=bad):
                r = run({"p.html": f"<p>Fee: {bad}</p>"})
                self.assertIn("naira-format", rules(r.findings, "warn"))

    def test_correct_naira_and_unrelated_n_words_pass(self):
        r = run({"p.html": "<p>Fee: ₦5,000 or ₦1,250.50. NIN 12345, N1 road, Room N12.</p>"})
        self.assertNotIn("naira-format", rules(r.findings))

    def test_vague_link_text_warns(self):
        r = run({"p.html": '<p>To apply <a href="/x">click here</a></p>'})
        self.assertIn("link-text", rules(r.findings, "warn"))


class JsxRules(unittest.TestCase):
    def test_inline_style_hex_errors_and_img_without_alt_errors(self):
        src = 'export const A = () => (<div style={{ color: "#ff0000" }}><img src="a.png" /></div>);\n'
        r = run({"A.tsx": src})
        self.assertEqual(r.code, 1)
        self.assertTrue({"raw-colour", "img-alt"} <= rules(r.findings, "error"))

    def test_two_primary_button_variants_warn(self):
        src = '<Button variant="primary">A</Button>\n<Button variant="primary">B</Button>\n'
        r = run({"A.jsx": src})
        self.assertIn("multiple-primary", rules(r.findings, "warn"))

    def test_styled_components_raw_colour_errors(self):
        src = "const Box = styled.div`\n  background: #fff;\n`;\n"
        r = run({"Box.tsx": src})
        self.assertEqual(r.code, 1)
        self.assertEqual([x["line"] for x in r.findings if x["rule"] == "raw-colour"], [2])

    def test_clean_component_passes(self):
        src = 'import { Button } from "@nigerian-design-system/react";\nexport const A = () => <Button variant="primary">Continue</Button>;\n'
        r = run({"A.tsx": src})
        self.assertEqual((r.code, r.findings), (0, []))


class Usage(unittest.TestCase):
    def test_missing_path_exits_2(self):
        with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            self.assertEqual(nds_check.main(["/no/such/path/xyz"]), 2)

    def test_folder_with_no_scannable_files_exits_2(self):
        r = run({"readme.txt": "hi"})
        self.assertEqual(r.code, 2)

    def test_node_modules_is_skipped(self):
        r = run({"node_modules/x/a.css": ".a{color:#000}", "ok.css": ".a{color:var(--nds-color-text-primary)}"})
        self.assertEqual((r.code, r.findings), (0, []))

    def test_unreadable_file_is_reported_as_an_error(self):
        r = run({"bad.css": b"\xff\xfe\x00not utf-8 \xc3\x28"})
        self.assertEqual(r.code, 1)
        self.assertIn("unreadable", rules(r.findings, "error"))

    def test_text_output_lists_findings_and_summary(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.css").write_text(".a { color: #000; }", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                code = nds_check.main([d])
        text = out.getvalue()
        self.assertEqual(code, 1)
        self.assertIn("a.css:1: error raw-colour:", text)
        self.assertIn("1 file(s) checked: 1 error(s), 0 warning(s).", text)
        self.assertIn("Not checked:", text)


class MorePageRules(unittest.TestCase):
    def test_page_without_h1_warns(self):
        page = GOOD_PAGE.replace("<h1>Apply for a passport</h1>", "")
        r = run({"index.html": page, **ASSETS})
        self.assertIn("no-h1", rules(r.findings, "warn"))

    def test_skip_link_after_another_link_warns(self):
        page = GOOD_PAGE.replace("<body>", '<body><a href="/">Home</a>')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("skip-link-order", rules(r.findings, "warn"))

    def test_vue_template_gets_component_rules_but_not_page_rules(self):
        src = '<template><div><img src="a.png"><p style="color:#fff">x</p></div></template>\n'
        r = run({"A.vue": src})
        self.assertTrue({"img-alt", "raw-colour"} <= rules(r.findings, "error"))
        self.assertFalse(rules(r.findings) & {"official-banner", "skip-link"})

    def test_jsx_second_h1_and_loose_hex_string_warn(self):
        src = 'const c = "#123456";\nconst A = () => <><h1>A</h1><h1>B</h1></>;\n'
        r = run({"A.jsx": src})
        self.assertTrue({"multiple-h1", "raw-colour"} <= rules(r.findings, "warn"))
        self.assertEqual(r.code, 0)


if __name__ == "__main__":
    unittest.main()
