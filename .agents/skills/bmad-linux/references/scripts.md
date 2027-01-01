# Scripts de shell

## Esqueleto seguro

```bash
#!/usr/bin/env bash
# O que faz, o que altera e como desfazer.
set -euo pipefail

simular=1
[ "${1:-}" = "--aplicar" ] && simular=0

executar() {
    if [ "$simular" -eq 1 ]; then
        printf 'simulação:'; printf ' %q' "$@"; printf '\n'
    else
        "$@"
    fi
}

destino="${DESTINO:?defina DESTINO}"
executar mkdir -p -- "$destino"
```

Por padrão o script só mostra o que faria; altera apenas com `--aplicar`.

## Regras

- Aspas em toda variável; `--` antes de caminhos.
- `mktemp -d` com `trap` para limpar o que ele mesmo criou.
- Não repita `sudo` dentro do script sem dizer o motivo no cabeçalho.
- Segredo por arquivo ou entrada padrão, nunca por argumento (aparece no `ps`).
- Rode `shellcheck script.sh` e `bash -n script.sh` antes de usar.
- Teste numa pasta descartável antes de apontar para dados reais.
