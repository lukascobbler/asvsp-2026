#!/bin/bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$SCRIPT_DIR/source"
HTML_DIR="$SCRIPT_DIR/html"
PDF_DIR="$SCRIPT_DIR/pdf"

only_html=false
target=""

usage() {
  echo "Usage: $0 [all|eventify|ads|arch] [--only-html]" >&2
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --only-html)
      only_html=true
      shift
      ;;
    all|eventify|full|ads|arch|system_architecture)
      if [[ -n "$target" ]]; then
        usage
      fi
      target="$1"
      shift
      ;;
    *)
      usage
      ;;
  esac
done

target="${target:-eventify}"

mkdir -p "$HTML_DIR"
if [[ "$only_html" = false ]]; then
  mkdir -p "$PDF_DIR"
fi

render_target() {
  local base_name="$1"
  local qmd_file="$SOURCE_DIR/${base_name}.qmd"
  local html_file="$SOURCE_DIR/${base_name}.html"
  local dest_html="$HTML_DIR/${base_name}.html"
  local dest_pdf="$PDF_DIR/${base_name}.pdf"

  quarto render "$qmd_file" --to revealjs

  if [ -d "$SOURCE_DIR/${base_name}_files" ]; then
    rm -rf "$HTML_DIR/${base_name}_files"
    mv "$SOURCE_DIR/${base_name}_files" "$HTML_DIR/"
  fi

  mv "$html_file" "$dest_html"

  if [[ "$only_html" = false ]]; then
    npx --yes decktape reveal --chrome-arg=--lang=en-US "$dest_html" "$dest_pdf"
  fi
}

case "$target" in
  all)
    render_target "Eventify"
    render_target "ADS_results"
    render_target "system_architecture"
    ;;
  ads)
    render_target "ADS_results"
    ;;
  arch|system_architecture)
    render_target "system_architecture"
    ;;
  eventify|full)
    render_target "Eventify"
    ;;
esac
