"""Behaviour tests for the reference generators. Run: python3 -m unittest -v test_tools (from tools/)."""
import importlib.util
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # some stdlib features look the module up while it executes
    spec.loader.exec_module(mod)
    return mod


gen = load("gen_components")
extract = load("extract")

GOOD_PAGE_MD = """# Button
Buttons let people do something.
## Live example
```
<button class="nds-button">Go</button>
```
```
import { Button } from "@nigerian-design-system/react";<Button  label="a  b">Go</Button>
```
## Overview
Use it to submit.
## References
- WCAG
"""


def quiet(fn, *args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = fn(*args)
    return code, out.getvalue(), err.getvalue()


class TidyReact(unittest.TestCase):
    def test_space_runs_become_line_breaks_outside_strings_only(self):
        self.assertEqual(gen.tidy_react('<Button  label="a  b">Go</Button>'),
                         '<Button\n  label="a  b">Go</Button>')

    def test_apostrophe_in_jsx_text_does_not_stop_formatting(self):
        self.assertEqual(gen.tidy_react("<Alert>Don't go</Alert>  <Button  variant='primary'/>"),
                         "<Alert>Don't go</Alert>\n  <Button\n  variant='primary'/>")


class GenComponents(unittest.TestCase):
    def test_writes_samples_and_drops_reference_sections(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "md"), Path(d, "out")
            src.mkdir()
            Path(src, "components_button.md").write_text(GOOD_PAGE_MD, encoding="utf-8")
            code, so, se = quiet(gen.main, str(src), str(out))
            text = Path(out, "button.md").read_text(encoding="utf-8")
        self.assertEqual(code, 0, se)
        self.assertIn("## HTML\n```html\n<button", text)
        self.assertIn('label="a  b"', text)
        self.assertIn("Source: https://www.design.gov.ng/components/button/", text)
        self.assertNotIn("## References", text)

    def test_page_without_samples_aborts_and_leaves_existing_files(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "md"), Path(d, "out")
            src.mkdir()
            out.mkdir()
            Path(out, "button.md").write_text("old", encoding="utf-8")
            Path(src, "components_button.md").write_text("# Button\nNo code here.\n", encoding="utf-8")
            code, so, se = quiet(gen.main, str(src), str(out))
            kept = Path(out, "button.md").read_text(encoding="utf-8")
        self.assertEqual(code, 1)
        self.assertIn("no HTML or React sample", se)
        self.assertEqual(kept, "old")

    def test_files_for_removed_components_are_deleted(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "md"), Path(d, "out")
            src.mkdir()
            out.mkdir()
            Path(out, "retired.md").write_text("old", encoding="utf-8")
            Path(src, "components_button.md").write_text(GOOD_PAGE_MD, encoding="utf-8")
            code, so, se = quiet(gen.main, str(src), str(out))
            names = sorted(p.name for p in out.iterdir())
        self.assertEqual(code, 0, se)
        self.assertEqual(names, ["button.md"])
        self.assertIn("removed 1: retired.md", so)


class Extract(unittest.TestCase):
    def test_unreadable_page_is_counted_as_a_failure_and_others_still_written(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "html"), Path(d, "md")
            src.mkdir()
            Path(src, "bad.html").write_bytes(b"\xff\xfe\xc3\x28")
            Path(src, "good.html").write_text("<main><h1>Hi</h1><p>Text</p></main>", encoding="utf-8")
            code, so, se = quiet(extract.main, str(src), str(out))
            good = Path(out, "good.md").read_text(encoding="utf-8")
        self.assertEqual(code, 1)
        self.assertIn("UNREADABLE: bad.html", se)
        self.assertEqual(good, "# Hi\nText\n")


if __name__ == "__main__":
    unittest.main()
