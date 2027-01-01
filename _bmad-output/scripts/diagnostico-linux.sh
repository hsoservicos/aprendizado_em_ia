#!/usr/bin/env bash
# Diagnóstico do terminal Linux. Somente leitura: não usa sudo, não acessa a rede,
# não grava arquivos e não imprime variáveis de ambiente.
# Uso: bash _bmad-output/scripts/diagnostico-linux.sh
set -u
export LC_ALL=C.UTF-8

secao() { printf '\n## %s\n' "$1"; }
tem() { command -v "$1" >/dev/null 2>&1; }

echo "Contém dados deste terminal (endereços, portas, usuário): não publique."

secao "Sistema"
if [ -r /etc/os-release ]; then
    # shellcheck source=/dev/null
    ( . /etc/os-release && echo "${PRETTY_NAME:-desconhecido}" )
fi
echo "kernel $(uname -r) $(uname -m)"
if tem systemd-detect-virt; then echo "virtualização: $(systemd-detect-virt 2>/dev/null || true)"; fi
if grep -qi microsoft /proc/version 2>/dev/null; then echo "executando no WSL"; fi
if [ -f /.dockerenv ] || [ -f /run/.containerenv ]; then echo "executando em contêiner"; fi
if [ -n "${SSH_CONNECTION:-}" ]; then echo "sessão remota por SSH: cuidado com rede, firewall e sshd"; fi

secao "Privilégio"
echo "usuário $(id -un) (uid $(id -u))"
if id -nG | tr ' ' '\n' | grep -qxE 'sudo|wheel|admin'; then
    echo "pode elevar com sudo (exige aprovação a cada ação)"
else
    echo "sem grupo de administração"
fi

secao "Recursos"
df -h / 2>/dev/null | tail -n 1 | awk '{print "disco /: " $4 " livres de " $2 " (" $5 " usado)"}'
if tem free; then free -h | awk '/^Mem:/ {print "memória: " $7 " disponíveis de " $2}'; fi
if tem nproc; then echo "processadores: $(nproc)"; fi
uptime -p 2>/dev/null || true

secao "Pendências"
if tem apt; then
    echo "atualizações no cache do apt: $(apt list --upgradable 2>/dev/null | grep -c '\[upgradable' || true)"
    if [ -e /var/cache/apt/pkgcache.bin ]; then
        echo "cache atualizado em $(date -r /var/cache/apt/pkgcache.bin '+%Y-%m-%d %H:%M')"
    fi
elif tem dnf; then
    echo "use 'dnf check-update' para ver atualizações (consulta a rede)"
fi
if [ -f /var/run/reboot-required ]; then echo "REINÍCIO DO SISTEMA PENDENTE"; else echo "sem pedido de reinício"; fi

secao "Serviços com falha"
if tem systemctl; then
    falhas="$(systemctl --failed --no-legend --plain 2>/dev/null | awk '{print $1}')"
    echo "${falhas:-nenhum}"
else
    echo "indisponível (sem systemd)"
fi

secao "Portas em escuta"
if tem ss; then
    ss -H -tln 2>/dev/null | awk '{print $4}' | sort -u
else
    echo "indisponível (sem ss)"
fi

secao "Ferramentas"
for ferramenta in git gh node python3 uv rtk tmux docker claude opencode waves lazbuild fpc; do
    if tem "$ferramenta"; then
        echo "$ferramenta: instalado em $(command -v "$ferramenta")"
    else
        echo "$ferramenta: ausente"
    fi
done
# versões só de ferramentas que não gravam nada ao informá-las
if tem git; then git --version; fi
if tem python3; then python3 --version; fi
if tem fpc; then echo "fpc $(fpc -iV 2>/dev/null)"; fi
if [ -r /usr/bin/lazbuild ] && tem dpkg-query; then
    dpkg-query -W -f='lazarus ${Version}\n' lazarus 2>/dev/null || true
fi
exit 0
