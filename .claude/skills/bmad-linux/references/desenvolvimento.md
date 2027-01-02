# Ambiente de desenvolvimento do projeto

## Conferir

```bash
git --version && node --version && python3 --version && uv --version
rtk --version
tmux -V
lazbuild --version && fpc -iV
```

Instalação do ambiente completo: `_bmad-output/scripts/install-linux.sh` (mostra o que falta e pede confirmação antes de instalar; `--simular` não executa). Passo a passo em `_bmad-output/getting-started.md`.

## Cuidados

- Ferramenta de usuário (`~/.local/bin`, `nvm`, `uv tool`) não precisa de `sudo`. `sudo npm install -g` e `sudo pip install` quebram o sistema.
- Não altere o Python do sistema; use ambiente virtual ou `uv`.
- Participar do grupo `docker` equivale a ter `root`. Diga isso antes de adicionar alguém.
- `docker system prune` e `docker volume rm` apagam dados: liste antes (`docker ps -a`, `docker volume ls`).
- Segredos em `.env` fora do git e com permissão `600`.

## Lazarus

```bash
sudo apt-get install -y lazarus
lazbuild --build-mode=Depuracao -B projeto.lpi
```

A primeira linha é privilegiada: peça aprovação. Detalhes em `bmad-objectpascal`, `references/lazarus.md`.

## Implantação

Nunca implante direto da máquina de desenvolvimento sem: versão identificada, cópia do que está em produção, plano de volta e verificação de saúde após subir.
