# Segurança

*English: please report vulnerabilities privately, through **Security → Report a
vulnerability** on GitHub. Do not open a public issue with the details.*

## Como avisar

1. Na página do repositório no GitHub, abra **Security → Report a vulnerability**.
2. Se o botão não aparecer, abra uma *issue* **sem detalhes**, só pedindo um canal privado.

Diga o arquivo ou script afetado, como reproduzir e o efeito. Não envie senhas, tokens nem
dados de terceiros.

## O que está no escopo

- Os scripts de `_bmad-output/scripts/` (em especial o que copia a base para outro projeto e os
  de instalação).
- As configurações de agente em `.claude/`, `.agents/` e `.opencode/`.
- A aplicação `coolify-tg-relay/`.

Falhas em ferramentas de terceiros (BMad, Impeccable, Claude Code, OpenCode e outras) devem ir
ao projeto de cada uma.

## Versões com correção

Só a `main` recebe correções. Quem adotou a base recebe uma cópia: compare e atualize os
arquivos no seu projeto.

## Cuidado ao usar

Agentes de IA executam comandos na sua máquina. Leia o que eles propõem antes de aprovar, e não
os use com segredos ou dados de clientes sem conferir a política do serviço.
