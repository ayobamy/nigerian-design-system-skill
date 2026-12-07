"""Behaviour tests for nds_check.py. Run: python3 -m unittest -v test_nds_check (from scripts/)."""
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location("nds_check", Path(__file__).resolve().parent / "nds_check.py")
nds_check = importlib.util.module_from_spec(_SPEC)
# Register before executing: on Python < 3.14, @dataclass looks the module up in sys.modules.
sys.modules["nds_check"] = nds_check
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


def run_paths(*argv):
    """Run main() on explicit argv; return (exit_code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = nds_check.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class ReviewRegressions(unittest.TestCase):
    """One test per finding from the first code review."""

    def test_folder_inside_build_dir_is_still_scanned(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d, "build", "site")
            site.mkdir(parents=True)
            Path(site, "a.css").write_text(".a { color: #000; }", encoding="utf-8")
            Path(site, "node_modules").mkdir()
            Path(site, "node_modules", "b.css").write_text(".b { color: #111; }", encoding="utf-8")
            code, out, err = run_paths("--json", str(site))
        self.assertEqual(code, 1, err)
        files = {Path(x["file"]).name for x in json.loads(out)["findings"]}
        self.assertEqual(files, {"a.css"})

    def test_id_selectors_made_of_hex_letters_are_not_colours(self):
        css = "#add-to-cart, #feed1:hover, #bad {\n  color: var(--nds-color-text-primary);\n}\n"
        r = run({"a.css": css})
        self.assertEqual((r.code, r.findings), (0, []))

    def test_colour_values_still_caught_next_to_selectors(self):
        r = run({"a.css": "#add { border: 1px solid #abc; background: oklch(0.5 0.1 120); }"})
        self.assertEqual([x["rule"] for x in r.findings], ["raw-colour", "raw-colour"])

    def test_scss_line_comments_are_ignored_but_urls_are_not_cut(self):
        scss = "// old: #ffffff\n.a { background: url(//cdn.example/x.png); color: #000; }\n"
        r = run({"a.scss": scss})
        self.assertEqual([(x["rule"], x["line"]) for x in r.findings], [("raw-colour", 2)])

    def test_google_fonts_import_in_css_file_is_an_error(self):
        r = run({"a.css": '@import url("https://fonts.googleapis.com/css2?family=Inter");'})
        self.assertEqual(r.code, 1)
        self.assertIn("google-fonts", rules(r.findings, "error"))

    def test_page_without_body_tag_still_gets_page_rules(self):
        r = run({"index.html": "<!doctype html><html><head><title>x</title></head><h1>Hi</h1></html>"})
        self.assertTrue({"official-banner", "skip-link"} <= rules(r.findings, "error"))

    def test_srcset_poster_and_css_urls_count_toward_weight(self):
        big = b"0" * (400 * 1024)
        page = GOOD_PAGE.replace(
            '<img src="/img/x.png" alt="">',
            '<img src="/img/x.png" alt="" srcset="/img/a.png 1x, /img/b.png 2x">'
            '<video poster="/img/p.png"></video><div style="background:url(\'/img/bg.png\')"></div>')
        files = {"index.html": page, **ASSETS, "img/a.png": b"0", "img/b.png": big,
                 "img/p.png": big, "img/bg.png": b"0"}
        r = run(files)
        self.assertIn("page-weight", rules(r.findings, "error"))  # 400 KB (largest srcset) + 400 KB poster

    def test_fonts_pulled_in_by_a_linked_stylesheet_are_counted(self):
        files = {"index.html": GOOD_PAGE, "img/x.png": b"0",
                 "assets/nds/nds.css": "@font-face { src: url('../fonts/inter.woff2'); }",
                 "assets/fonts/inter.woff2": b"0" * (750 * 1024)}
        r = run(files)
        self.assertIn("page-weight", rules(r.findings, "error"))

    def test_canonical_link_is_not_an_asset(self):
        page = GOOD_PAGE.replace("</head>", '<link rel="canonical" href="/about/"></head>')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.findings, [])

    def test_asset_outside_site_root_is_not_read(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d, "site")
            site.mkdir()
            Path(d, "secret.png").write_bytes(b"0" * (800 * 1024))
            page = GOOD_PAGE.replace('src="/img/x.png"', 'src="../secret.png"').replace(
                '<link rel="stylesheet" href="/assets/nds/nds.css">', "")
            Path(site, "index.html").write_text(page, encoding="utf-8")
            code, out, err = run_paths("--json", str(site))
        found = json.loads(out)["findings"]
        self.assertNotIn("page-weight", rules(found))
        self.assertTrue(any("outside site root" in x["message"] for x in found))

    def test_jsx_img_with_gt_inside_braces_and_alt_is_fine(self):
        r = run({"A.tsx": 'const A = () => <img src={a > b ? x : y} alt="" />;\n'})
        self.assertNotIn("img-alt", rules(r.findings))

    def test_jsx_img_with_spread_props_only_warns(self):
        r = run({"A.tsx": "const A = (p) => <img {...p} />;\n"})
        self.assertEqual(r.code, 0)
        self.assertIn("img-alt", rules(r.findings, "warn"))

    def test_jsx_anchor_href_made_of_hex_letters_is_not_a_colour(self):
        r = run({"A.tsx": 'const A = () => <a href="#feed">Feed</a>;\n'})
        self.assertEqual((r.code, r.findings), (0, []))

    def test_unsupported_file_given_by_name_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "notes.txt")
            p.write_text("hi", encoding="utf-8")
            code, out, err = run_paths(str(p))
        self.assertEqual(code, 2)
        self.assertIn("unsupported file type", err)

    def test_empty_skip_link_target_is_an_error(self):
        page = GOOD_PAGE.replace('class="nds-skip-link" href="#main"', 'class="nds-skip-link" href="#"')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("skip-link-target", rules(r.findings, "error"))

    def test_skip_link_order_compares_columns_on_one_line(self):
        page = GOOD_PAGE.replace('<a class="nds-skip-link"', '<a href="/">Home</a><a class="nds-skip-link"')
        r = run({"index.html": page, **ASSETS})
        self.assertIn("skip-link-order", rules(r.findings, "warn"))

    def test_html_comments_and_scripts_are_not_content(self):
        page = GOOD_PAGE.replace("</main>", "<!-- removed fonts.googleapis.com and N5,000 --></main>").replace(
            "</body>", '<script>const s = "NGN 5000"; const t = ">here<";</script></body>')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.findings, [])

    def test_vue_style_binding_and_modern_colour_functions(self):
        r = run({"A.vue": "<template><p :style=\"{color:'#ff0000'}\">x</p></template>",
                 "b.css": ".b { color: hwb(0 0% 0%); }"})
        self.assertEqual([x["rule"] for x in r.findings], ["raw-colour", "raw-colour"])

    def test_control_characters_in_file_names_are_not_printed(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "evil\x1b[31m.css")
            p.write_text(".a { color: #000; }", encoding="utf-8")
            code, out, err = run_paths(str(p))
        self.assertNotIn("\x1b", out)
        self.assertIn("evil?[31m.css", out)

    def test_bad_max_kb_and_root_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.css").write_text(".a{}", encoding="utf-8")
            self.assertEqual(run_paths("--max-kb", "0", d)[0], 2)
            self.assertEqual(run_paths("--root", str(Path(d, "nope")), d)[0], 2)


class SecondReviewRegressions(unittest.TestCase):
    """One test per finding from the re-review."""

    def test_nul_byte_in_asset_url_does_not_crash(self):
        page = GOOD_PAGE.replace('src="/img/x.png"', 'src="a%00b.png" srcset="c%00d.png 2x"')
        r = run({"index.html": page, "later.css": ".a { color: #000; }", **ASSETS})
        self.assertEqual(r.code, 1)  # from later.css, which must still be checked
        self.assertIn("raw-colour", rules(r.findings, "error"))
        self.assertTrue(any("unresolvable" in x["message"] for x in r.findings))

    def test_comment_opener_inside_a_string_does_not_hide_code(self):
        src = 'const g = "assets/*";\nexport default () => <img src="x.png" />;\n/* note */\n'
        r = run({"g.jsx": src})
        self.assertIn("img-alt", rules(r.findings, "error"))
        css = '.a::after { content: "/*"; color: #000; }\n/* real comment */\n'
        r2 = run({"a.css": css})
        self.assertIn("raw-colour", rules(r2.findings, "error"))

    def test_apostrophe_in_jsx_text_does_not_hide_comments(self):
        src = "const A = () => <p>Don't</p>;\n// const c = '#ff0000';\n"
        r = run({"A.jsx": src})
        self.assertEqual((r.code, r.findings), (0, []))

    def test_stray_backtick_in_jsx_text_does_not_hide_comments(self):
        src = '<p>Use the ` key</p>\n/* was "#fff" */\nconst x = <img src="a.png" />;\n'
        r = run({"bt.jsx": src})
        self.assertEqual([(x["rule"], x["line"]) for x in r.findings], [("img-alt", 3)])

    def test_tagged_templates_still_count_as_strings(self):
        src = "const B = styled.div`\n  content: '/*';\n  color: #000;\n`;\n"
        r = run({"B.tsx": src})
        self.assertIn("raw-colour", rules(r.findings, "error"))

    def test_css_import_in_linked_stylesheet_is_counted(self):
        files = {"index.html": GOOD_PAGE, "img/x.png": b"0",
                 "assets/nds/nds.css": '@import "theme.css";',
                 "assets/nds/theme.css": "/*" + "x" * (720 * 1024) + "*/"}
        r = run(files)
        self.assertIn("page-weight", rules(r.findings, "error"))

    def test_data_uri_in_srcset_is_not_split_on_commas(self):
        page = GOOD_PAGE.replace('alt=""', 'alt="" srcset="data:image/png;base64,AAAA 1x, /img/x.png 2x"')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual(r.findings, [])

    def test_google_fonts_in_style_attribute_reported_once(self):
        page = GOOD_PAGE.replace('<p class="intro">',
                                 '<p style="background:url(https://fonts.gstatic.com/x.woff2)">')
        r = run({"index.html": page, **ASSETS})
        self.assertEqual([x["rule"] for x in r.findings].count("google-fonts"), 1)

    def test_bidi_override_in_file_name_is_not_printed(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "x‮gpj.css")
            p.write_text(".a { color: #000; }", encoding="utf-8")
            code, out, err = run_paths(str(p))
        self.assertNotIn("‮", out)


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
