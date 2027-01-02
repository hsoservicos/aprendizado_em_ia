#!/usr/bin/env bash
# Prepara a máquina (Ubuntu/Debian) para usar esta base.
# NÃO instala a base no projeto: isso é feito pelo adotar-base.py.
set -euo pipefail

NVM_VERSAO="v0.42.0"
NODE_VERSAO="24"
NODE_MINIMO=22
AGENTE="claude"
SIMULAR=0

ajuda() {
    printf '%s\n' \
        "Uso: bash install-linux.sh [--agente claude|opencode|todos] [--simular]" \
        "  --agente   agente de codificação a instalar (padrão: claude)" \
        "  --simular  só mostra o que faria" \
        "Nada é executado sem a sua confirmação."
}

while [ $# -gt 0 ]; do
    case "$1" in
        --simular) SIMULAR=1 ;;
        --agente) AGENTE="${2:-}"; shift || true ;;
        --help | -h) ajuda; exit 0 ;;
        *) printf 'opção desconhecida: %s\n' "$1" >&2; ajuda >&2; exit 2 ;;
    esac
    shift || true
done
case "$AGENTE" in
    claude | opencode | todos) ;;
    *) printf 'agente desconhecido: %s\n' "$AGENTE" >&2; exit 2 ;;
esac

PACOTES=()
PASSOS=()
# o nvm só vale no shell que o carrega; cada passo roda em um shell próprio
CARREGAR_NVM='[ ! -s "$HOME/.nvm/nvm.sh" ] || . "$HOME/.nvm/nvm.sh"'

tem() { command -v "$1" >/dev/null 2>&1; }

pacote() {  # comando, pacote do apt
    if tem "$1"; then
        printf 'ok: %s\n' "$1"
    else
        printf 'falta: %s (pacote %s)\n' "$1" "$2"
        PACOTES+=("$2")
    fi
}

pacote git git
pacote curl curl
pacote python3 python3
pacote rg ripgrep
pacote gh gh
if [ ${#PACOTES[@]} -gt 0 ]; then
    PASSOS+=("sudo apt-get update" "sudo apt-get install -y ${PACOTES[*]}")
fi

if tem python3 && ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))' 2>/dev/null; then
    printf 'aviso: a base pede Python 3.12 ou mais novo (o uv instala: uv python install 3.13)\n'
fi

if tem uv; then
    printf 'ok: uv\n'
else
    printf 'falta: uv\n'
    PASSOS+=("curl -LsSf https://astral.sh/uv/install.sh | sh")
fi

node_maior=0
if tem node; then
    node_maior="$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null || printf 0)"
fi
if [ "$node_maior" -ge "$NODE_MINIMO" ]; then
    printf 'ok: node\n'
else
    printf 'falta: node %s ou mais novo\n' "$NODE_MINIMO"
    PASSOS+=("curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/$NVM_VERSAO/install.sh | bash")
    PASSOS+=("$CARREGAR_NVM; nvm install $NODE_VERSAO")
fi

agente_npm() {  # comando, pacote do npm
    if tem "$1"; then
        printf 'ok: %s\n' "$1"
    else
        printf 'falta: %s\n' "$1"
        PASSOS+=("$CARREGAR_NVM; npm install -g $2")
    fi
}
if [ "$AGENTE" != "opencode" ]; then agente_npm claude @anthropic-ai/claude-code; fi
if [ "$AGENTE" != "claude" ]; then agente_npm opencode @opencode/cli; fi

proximos_passos() {
    local pasta="${BASH_SOURCE[0]%/*}"
    printf '\n%s\n' "RTK é opcional; instale pelo projeto oficial: https://github.com/rtk-ai/rtk"
    printf 'Próximo passo, para levar a base ao seu projeto:\n'
    printf '  python3 %s/adotar-base.py /caminho/do/projeto --agente %s\n' "$pasta" "$AGENTE"
}

if [ ${#PASSOS[@]} -eq 0 ]; then
    printf '\nNada a instalar.\n'
    proximos_passos
    exit 0
fi

printf '\nComandos:\n'
printf '  %s\n' "${PASSOS[@]}"
if [ "$SIMULAR" -eq 1 ]; then
    printf '\nSimulação: nada foi executado.\n'
    proximos_passos
    exit 0
fi

resposta=""
read -r -p $'\nExecutar estes comandos? (s/N) ' resposta || true
if [ "$resposta" != "s" ] && [ "$resposta" != "S" ]; then
    printf 'Nada foi executado.\n'
    exit 0
fi

for passo in "${PASSOS[@]}"; do
    printf '\n+ %s\n' "$passo"
    bash -c "set -o pipefail; $passo" || { printf 'falhou: %s\n' "$passo" >&2; exit 1; }
done
printf '\nPronto. Abra um terminal novo para atualizar o PATH.\n'
proximos_passos
