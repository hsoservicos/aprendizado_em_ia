#!/usr/bin/env bash
# Confere o recuo de 3 espaços em todo bloco ```pascal e compila e executa os
# programas completos (blocos ```pascal que começam com
# "program") das skills Object Pascal, Delphi e de serviços, com verificação de
# vazamento. Requer Free Pascal. Defina FPC para usar um compilador fora do PATH.
# Programas que usam o Horse só são compilados (não executados, pois são
# servidores) e apenas quando HORSE_SRC aponta para a pasta src do framework.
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

skills=("$root/.claude/skills/bmad-objectpascal" "$root/.claude/skills/bmad-delphi"
  "$root/.claude/skills/bmad-pascal-services")

# Recuo: múltiplos de 3 espaços, sem tabulação.
bad_indent="$(find "${skills[@]}" -name '*.md' -print0 | sort -z | xargs -0 awk '
  /^```pascal[[:space:]]*$/ { inside = 1; next }
  /^```/                    { inside = 0; next }
  inside && NF {
    match($0, /^[ \t]*/)
    if (substr($0, 1, RLENGTH) ~ /\t/ || RLENGTH % 3) print FILENAME ":" FNR ": " $0
  }
')"
if [ -n "$bad_indent" ]; then
  echo "FALHA: recuo diferente de 3 espaços" >&2
  echo "$bad_indent" >&2
  exit 1
fi
echo "recuo: ok"

total=0
failed=0
skipped=0
while IFS= read -r md; do
  awk -v out="$work" -v tag="$(basename "$(dirname "$(dirname "$md")")")-$(basename "$md" .md)" '
    /^```pascal[[:space:]]*$/ { inside = 1; first = 1; file = ""; next }
    /^```/                    { inside = 0; next }
    inside && first           { first = 0; if ($0 ~ /^program /) file = out "/" tag "-" ++n ".pas" }
    inside && file != ""      { print > file }
  ' "$md"
done < <(find "${skills[@]}" -name '*.md' | sort)

for src in "$work"/*.pas; do
  [ -e "$src" ] || break
  name="$(basename "$src" .pas)"
  flags=()
  server=0
  if grep -Eq '\bHorse[,;]' "$src"; then
    if [ -z "${HORSE_SRC:-}" ]; then
      skipped=$((skipped + 1)); echo "pulado (defina HORSE_SRC): $name"
      continue
    fi
    flags=(-Fu"$HORSE_SRC" -Fi"$HORSE_SRC")
    server=1
  fi
  total=$((total + 1))
  mkdir -p "$work/$name.d"
  if ! "$FPC" -gh "${flags[@]}" -FU"$work/$name.d" -FE"$work" -o"$work/$name" "$src" >"$work/$name.log" 2>&1; then
    failed=$((failed + 1)); echo "FALHA compilação: $name"; grep -E 'Error|Fatal' "$work/$name.log" || true
    continue
  fi
  if [ "$server" -eq 1 ]; then
    echo "ok (só compilado): $name"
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

echo "exemplos: $total, falhas: $failed, pulados: $skipped"
[ "$total" -gt 0 ] && [ "$failed" -eq 0 ]
