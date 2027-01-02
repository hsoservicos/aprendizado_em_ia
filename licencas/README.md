# Compilação de licenças

**Atualizado em 2027-01-01.** Reúne as licenças do projeto, do que ele redistribui, das
dependências das aplicações e das ferramentas que ele usa.

Num projeto que adotou a base, esta pasta se chama `licencas-da-base/` e cobre só o que veio da
base (nem tudo o que está listado é copiado). A licença do seu projeto é escolha sua.

## Política

1. O que este repositório **distribui** é livre ou open source, e vai acompanhado do texto da
   licença.
2. Toda **dependência** nova precisa de licença livre ou open source, conferida na fonte e
   registrada aqui antes de entrar.
3. **Ferramentas externas** livres têm preferência. As que não são livres estão na lista de
   exceções abaixo, para que a escolha seja consciente.

Isto é um levantamento técnico, não é parecer jurídico.

## O projeto

O conteúdo próprio da base (especialistas, scripts, guias e aplicações) está sob a **MIT**:
[`aprendizado-em-ia.txt`](aprendizado-em-ia.txt), o mesmo texto do arquivo `LICENSE` da base.

Os especialistas `bmad-objectpascal`, `bmad-delphi`, `bmad-pascal-services`, `bmad-angular21`,
`bmad-java21`, `bmad-windows`, `bmad-linux`, `bmad-project-profile` e os agentes
correspondentes são texto próprio, sob a MIT. Ensinar a usar uma tecnologia não a inclui aqui:
a licença do produto (por exemplo, o Delphi) continua sendo a do fabricante.

## Redistribuído no repositório

| Componente | Versão | Licença | Onde está | Texto |
|------------|--------|---------|-----------|-------|
| BMad Method | 7.3.0 | MIT | `.claude/skills/`, `_bmad/` | [`bmad-method-7.txt`](bmad-method-7.txt) |
| BMad Method | 6.12.4 | MIT | `.agents/skills/`, `.opencode/commands/`, `_bmad/v6/` | [`bmad-method-6.txt`](bmad-method-6.txt) |
| bmad-loop | `main` 1bb0c431 | MIT | `.claude/skills/bmad-loop-*` | [`bmad-loop.txt`](bmad-loop.txt) |
| Impeccable | 4.13.22 | Apache-2.0 | `*/skills/impeccable/` | [`impeccable.txt`](impeccable.txt), [`impeccable-NOTICE.md`](impeccable-NOTICE.md) |
| modern-screenshot (dentro do Impeccable) | — | MIT | `modern-screenshot.umd.js` | [`modern-screenshot.txt`](modern-screenshot.txt) |
| asd-ste100 (skill de Nuel Young, com acréscimos em português) | 0.6.0 | MIT | `*/skills/asd-ste100/` | [`asd-ste100-skill.txt`](asd-ste100-skill.txt) |
| Riaworks Waves | 3.6.12.4 | MIT | `_bmad-output/vendor/`, `.agents/skills/waves-*`, `riaworks_waves-3.6.12.4-py3-none-any.whl` | [`riaworks-waves.txt`](riaworks-waves.txt) |

## Dependências da aplicação (`coolify-tg-relay/`)

Diretas e indiretas, resolvidas com `uv pip compile` e conferidas no PyPI. São baixadas na
instalação; não vão dentro do repositório.

| Pacote | Licença |
|--------|---------|
| annotated-doc | MIT |
| annotated-types | MIT |
| anyio | MIT |
| certifi | MPL-2.0 |
| click | BSD-3-Clause |
| colorama | BSD-3-Clause |
| fastapi | MIT |
| h11 | MIT |
| httpcore | BSD-3-Clause |
| httptools | MIT |
| httpx | BSD-3-Clause |
| idna | BSD-3-Clause |
| iniconfig | MIT |
| opentelemetry-api | Apache-2.0 |
| packaging | Apache-2.0 OR BSD-2-Clause |
| pluggy | MIT |
| pydantic | MIT |
| pydantic-core | MIT |
| pygments | BSD-2-Clause |
| pytest | MIT |
| pytest-asyncio | Apache-2.0 |
| python-dotenv | BSD-3-Clause |
| pyyaml | MIT |
| ruff | MIT |
| starlette | BSD-3-Clause |
| typing-extensions | PSF-2.0 |
| typing-inspection | MIT |
| uvicorn | BSD-3-Clause |
| uvloop | Apache-2.0 / MIT |
| watchfiles | MIT |
| websockets | BSD-3-Clause |

`certifi` usa a MPL-2.0 (copyleft por arquivo): alterar os arquivos dele exige publicar essas
alterações. As imagens de contêiner `python:3.x-slim` reúnem Debian e CPython, cada pacote com
a sua licença livre.

## Usado na verificação automática

Executado pelo GitHub Actions; não é redistribuído aqui. Fixado por commit no workflow.

| Action | Versão | Licença |
|--------|--------|---------|
| actions/checkout | 7.0.1 | MIT |
| actions/setup-python | 7.1.0 | MIT |
| astral-sh/setup-uv | 10.4.2 | MIT |

## Ferramentas externas livres ou open source

Instaladas por quem usa; não são redistribuídas aqui.

| Ferramenta | Licença |
|------------|---------|
| Git | GPL-2.0 |
| nvm | MIT |
| Python | PSF-2.0 |
| Node.js | MIT |
| uv | Apache-2.0 / MIT |
| GitHub CLI (`gh`) | MIT |
| ripgrep | Unlicense / MIT |
| tmux | ISC |
| RTK | Apache-2.0 |
| OpenCode | MIT |
| Superpowers | MIT |
| CrewAI | MIT |
| REA (`rea-agents`) | MIT |
| Ghidra | Apache-2.0 |
| GitHub MCP Server | MIT |
| Manim Community (vídeo) | MIT; usa `pycairo` (LGPL-2.1 ou MPL-1.1), `manimpango` (MIT) e PyAV (BSD-3-Clause) |
| Piper (voz) | GPL-3.0; a voz `pt_BR-faber-medium` usa um conjunto de dados CC0 |
| Mermaid | MIT |
| Lazarus (IDE) | GPL; biblioteca LCL em LGPL modificada |
| Free Pascal | compilador GPL; RTL em LGPL modificada (permite ligar a programas fechados) |
| Horse | MIT |
| Angular | MIT |
| OpenJDK | GPL-2.0 com Classpath Exception |
| Docker Engine | Apache-2.0 |
| PowerShell, winget | MIT |
| Coolify / Coolify CLI | Apache-2.0 / MIT |
| Traefik / nginx / cloudflared | MIT / BSD-2-Clause / Apache-2.0 |

## Exceções: não são livres

| Item | Situação | Papel aqui | Alternativa livre |
|------|----------|------------|-------------------|
| Claude Code | proprietário (termos comerciais da Anthropic) | **agente principal** | OpenCode (MIT) |
| Modelos de IA (Anthropic e outros provedores) | serviço pago ou com termos próprios | os agentes dependem de um modelo | modelo de pesos abertos local no OpenCode (não testado nesta base) |
| FreeBuff | código publicado como MIT/Apache-2.0, mas o serviço é fechado e pode usar o conteúdo | secundário, opcional | OpenCode |
| Delphi / RAD Studio | comercial (a Community Edition é gratuita com restrições, não é open source) | só em projetos que já usam Delphi | **Lazarus + Free Pascal**, a base padrão |
| Norma e dicionário ASD-STE100 | © ASD; gratuitos a pedido, sem direito de redistribuir | referência da skill `asd-ste100`; o PDF fica só na máquina de cada um | — |
| Windows / Windows Server | proprietário | sistema suportado | Linux |
| Hopper e IDA | proprietários | provedores opcionais do REA | Ghidra |
| GitHub, Cloudflare | serviços de terceiros | hospedagem e túnel, opcionais para quem adota | Git em servidor próprio, Traefik |
| Docker Desktop | termos próprios, pago em empresas grandes | não é necessário | Docker Engine |

## Textos de terceiros apenas citados

O processo de explicação da skill `asd-ste100` segue o
[guia de Luca Amann](https://amanndev.com/asd-ste100), que tem direitos reservados: a base
descreve as etapas com palavras próprias e dá o link. ASD-STE100 é marca registrada da ASD, e
este projeto não tem vínculo com ela.

## Marcas

BMad, BMad Method e BMad Core são marcas da BMad Code, LLC, e a licença MIT não as cobre. Este
projeto é independente: **não é oficial, endossado nem certificado** pela BMad Code. O prefixo
`bmad-` nos especialistas próprios indica apenas compatibilidade com o método. Os demais nomes
pertencem aos seus donos.

## Como manter

Ao acrescentar ou atualizar um componente: confira a licença no arquivo da própria fonte, copie
o texto para esta pasta, atualize as tabelas e rode
`python3 -m unittest discover -s _bmad-output/scripts/tests`.
