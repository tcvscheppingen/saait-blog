#!/bin/sh
set -eu

for md in pages/*.md; do
    [ -f "$md" ] || continue
    html=${md%.md}.html
    smu -n < "$md" > "$html"
    printf 'Converted %s -> %s\n' "$md" "$html"
done

