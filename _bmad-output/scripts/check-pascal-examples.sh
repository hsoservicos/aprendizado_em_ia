#!/usr/bin/env bash
# Compila e executa os programas completos (blocos ```pascal que começam com
# "program") das skills Object Pascal e Delphi, com verificação de vazamento.
# Requer Free Pascal. Defina FPC para usar um compilador fora do PATH.
set -euo pipefail

FPC="${FPC:-fpc}"
command -v "$FPC" >/dev/null || { echo "Free Pascal não encontrado (defina FPC=...)" >&2; exit 2; }

root="$(cd "$(dirname "$0")/../.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

leaked() { grep -Eq '^[1-9][0-9]* unfreed memory blocks' "$@"; }

# Autoteste: um vazamento proposital precisa ser detectado.
printf 'program selftest;\n{$MODE DELPHI}\nuses Classes;\nbegin TStringList.Create; end.\n' >"$work/selftest.pas"
"$FPC" -gh -FE"$work" -o"$work/selftest" "$work/selftest.pas" >/dev/null
"$work/selftest" >"$work/selftest.out" 2>&1 || true
leaked "$work/selftest.out" || { echo "o detector de vazamentos não funciona neste compilador" >&2; exit 2; }
rm "$work/selftest.pas"

total=0
failed=0
while IFS= read -r md; do
  awk -v out="$work" -v tag="$(basename "$(dirname "$(dirname "$md")")")-$(basename "$md" .md)" '
    /^```pascal[[:space:]]*$/ { inside = 1; first = 1; file = ""; next }
    /^```/                    { inside = 0; next }
    inside && first           { first = 0; if ($0 ~ /^program /) file = out "/" tag "-" ++n ".pas" }
    inside && file != ""      { print > file }
  ' "$md"
done < <(find "$root/.claude/skills/bmad-objectpascal" "$root/.claude/skills/bmad-delphi" -name '*.md' | sort)

for src in "$work"/*.pas; do
  [ -e "$src" ] || break
  total=$((total + 1))
  name="$(basename "$src" .pas)"
  if ! "$FPC" -gh -FE"$work" -o"$work/$name" "$src" >"$work/$name.log" 2>&1; then
    failed=$((failed + 1)); echo "FALHA compilação: $name"; grep -E 'Error|Fatal' "$work/$name.log" || true
    continue
  fi
  if ! "$work/$name" >"$work/$name.out" 2>"$work/$name.heap"; then
    failed=$((failed + 1)); echo "FALHA execução: $name"; cat "$work/$name.out" "$work/$name.heap"
    continue
  fi
  if leaked "$work/$name.heap" "$work/$name.out"; then
    failed=$((failed + 1)); echo "VAZAMENTO: $name"; cat "$work/$name.heap"
    continue
  fi
  echo "ok: $name"
done

echo "exemplos: $total, falhas: $failed"
[ "$total" -gt 0 ] && [ "$failed" -eq 0 ]
