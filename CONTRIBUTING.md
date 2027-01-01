# Como contribuir

*English: contributions are welcome. Open an issue to discuss, then a pull request. Only free
or open source content is accepted.*

Relatos de problema, dúvidas e correções são bem-vindos, em português, inglês ou espanhol.

## Antes de começar

- Para mudanças grandes, abra antes uma *issue* explicando o problema que quer resolver.
- Falha de segurança não vai em *issue*: veja [SECURITY.md](SECURITY.md).

## Regras do repositório

1. **Skills próprias mudam nas duas árvores**: `.claude/skills/` (BMad 7) e `.agents/skills/`
   (BMad 6). Não rode o instalador do BMad 6 aqui: ele desfaz a versão 7 do Claude Code.
2. **Só livre ou open source.** Confira a licença na própria fonte, registre em `licencas/` e
   guarde o texto quando o componente for copiado. Sem licença declarada, não entra.
3. **Repositório público:** nada de senhas, tokens, dados pessoais, nomes de projetos de
   terceiros, domínios ou identificadores de infraestrutura, nem nos testes.
4. Comportamento novo ou correção vem com teste.
5. Não envie os *hooks* que o `bmad-loop init` grava em `.claude/settings.json`.

## Testar

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
cd coolify-tg-relay && uv run pytest     # só se mexer na aplicação (Linux)
```

Alguns testes são pulados quando falta `pwsh` ou `shellcheck`, e os de `sh`/`bash` são pulados no
Windows. No GitHub, os testes da base rodam no Linux e no Windows a cada *pull request*.

## Enviar

Crie um ramo, faça commits pequenos com mensagens que digam o motivo, atualize o
[CHANGELOG.md](CHANGELOG.md) e abra um *pull request* para a `main`.

Ao contribuir, você concorda que o seu texto e o seu código sejam distribuídos sob a
[licença MIT](LICENSE).
