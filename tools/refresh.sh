#!/usr/bin/env bash
# Rebuild skills/nigerian-design-system/references/components/ from the live design.gov.ng docs.
# Usage: tools/refresh.sh            (run from the repo root)
# Needs: bash, curl, python3. Review the diff by hand before committing: the generator
# condenses pages mechanically, and tokens.md / content-and-brand.md / SKILL.md are
# maintained by hand and are not touched.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

SITE="https://www.design.gov.ng"
COMPONENTS=(accordion alert badge banner breadcrumb button card checkbox combo-box
  contact-block cookie data-table date-input error-summary file-upload footer form-field
  header input-group key-figures language-switcher link lockup modal pagination radio
  search-field select stepper tabs text-input textarea toast toggle video-embed)

mkdir -p "$WORK/html" "$WORK/md"
failed=0
for c in "${COMPONENTS[@]}"; do
  if ! curl -fsS --max-time 30 -o "$WORK/html/components_${c}.html" "$SITE/components/${c}/"; then
    echo "failed to fetch component: $c" >&2
    failed=1
  fi
done
if [ "$failed" -ne 0 ]; then
  echo "one or more pages failed to download; nothing was changed" >&2
  exit 1
fi

python3 -I "$ROOT/tools/extract.py" "$WORK/html" "$WORK/md"
python3 -I "$ROOT/tools/gen_components.py" "$WORK/md" "$ROOT/skills/nigerian-design-system/references/components"
echo "Done. Review with: git diff --stat && git diff"
