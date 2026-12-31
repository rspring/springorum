#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./ocr_sweep_one_page.sh "input.pdf" 58
#
# Output:
#   ./out/<variant>.pdf
#   ./out/<variant>.txt

IN="${1:?Geef input PDF op}"
PAGE="${2:?Geef paginanummer op (1-based, zoals in je PDF viewer)}"

# Pas aan als je wilt:
LANG="deu_frak"
OUTDIR="out"
WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

mkdir -p "$OUTDIR"

# --- 1) Extract single page ---
# qpdf gebruikt 1-based paginanummers (handig)
PAGEPDF="$WORKDIR/page_${PAGE}.pdf"
qpdf --empty --pages "$IN" "$PAGE" -- "$PAGEPDF"

echo "Extracted page $PAGE -> $PAGEPDF"
echo "Running OCR variants..."

# Helper: run one variant
run_variant () {
  local name="$1"; shift
  local outpdf="${OUTDIR}/${name}.pdf"
  local outtxt="${OUTDIR}/${name}.txt"

  echo "==> ${name}"
  # --sidecar schrijft herkende tekst naar txt
  # We voeren OCR op de single-page pdf, dus geen --pages nodig.
  ocrmypdf \
    -l "$LANG" \
    --redo-ocr \
    --sidecar "$outtxt" \
    "$@" \
    "$PAGEPDF" \
    "$outpdf" \
    >/dev/null

  # Kleine sanity check
  local chars
  chars=$(wc -c < "$outtxt" | tr -d ' ')
  echo "    text chars: $chars"
}

# --- 2) Variants ---
# Tesseract PSM (Page Segmentation Mode) is vaak de grootste winst:
# 1 = automatische layout + OSD, 3 = auto, 4 = single column,
# 6 = single uniform block, 11/12 = sparse text.
#
# Daarnaast: deskew/clean/rotate-pages kan voor rare regelvolgorde helpen.

# Baselines: alleen PSM wisselen (jouw huidige zit rond psm=1)
run_variant "psm1_clean"          --clean --optimize 1 --tesseract-pagesegmode 1
run_variant "psm3_clean"          --clean --optimize 1 --tesseract-pagesegmode 3
run_variant "psm4_clean"          --clean --optimize 1 --tesseract-pagesegmode 4
run_variant "psm6_clean"          --clean --optimize 1 --tesseract-pagesegmode 6
run_variant "psm11_clean"         --clean --optimize 1 --tesseract-pagesegmode 11
run_variant "psm12_clean"         --clean --optimize 1 --tesseract-pagesegmode 12

# Deskew + rotate-pages: helpt vaak als regels “springen” of volgorde gek doet
run_variant "psm6_deskew"         --deskew --clean --optimize 1 --tesseract-pagesegmode 6
run_variant "psm4_deskew"         --deskew --clean --optimize 1 --tesseract-pagesegmode 4
run_variant "psm6_rotate_deskew"  --rotate-pages --deskew --clean --optimize 1 --tesseract-pagesegmode 6

# Minder agressief schoonmaken (soms maakt --clean dingen juist slechter)
run_variant "psm6_noclean"         --optimize 1 --tesseract-pagesegmode 6
run_variant "psm4_noclean"         --optimize 1 --tesseract-pagesegmode 4

echo
echo "Done. Results in: $OUTDIR/"
echo "Tip: vergelijk teksten met bijv:"
echo "  meld $OUTDIR/*.txt"
echo "  diff -u $OUTDIR/psm4_clean.txt $OUTDIR/psm6_deskew.txt | less"
