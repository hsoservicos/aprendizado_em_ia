#!/bin/sh
# Abre o OpenCode com o MCP do GitHub em somente leitura, só nesta sessão.
# O token vem do `gh` e fica apenas no ambiente do processo: nada é gravado em arquivo.
# `--standalone` é necessário porque o serviço em segundo plano não recebe o ambiente.
# Uso: sh _bmad-output/scripts/opencode-github.sh [opções do OpenCode]

if ! token=$(gh auth token 2>/dev/null) || [ -z "$token" ]; then
    echo "Sem credencial do gh. Execute: gh auth login" >&2
    exit 1
fi

GITHUB_MCP_TOKEN="$token" \
OPENCODE_CONFIG_CONTENT='{"mcp":{"github":{"type":"remote","url":"https://api.githubcopilot.com/mcp/","oauth":false,"disabled":false,"headers":{"Authorization":"Bearer {env:GITHUB_MCP_TOKEN}","X-MCP-Readonly":"true","X-MCP-Toolsets":"context,repos,issues,pull_requests,actions","X-MCP-Lockdown":"true"}}}}' \
exec opencode --standalone "$@"
