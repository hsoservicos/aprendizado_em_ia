# Mudanças

Segue o formato do [Keep a Changelog](https://keepachangelog.com/pt-BR/). Ainda não há versão
publicada; a primeira será a `1.0.0`.

## [Não publicado]

### Adicionado

- Especialistas em Object Pascal, Delphi, serviços em Pascal, Windows e Linux (#2, #4).
- Questionário do projeto, que gera `docs/perfil-do-projeto.md` (#2, #5).
- BMad 7.3.0 e `bmad-loop` para o Claude Code; OpenCode e FreeBuff seguem no BMad 6 (#6).
- Licença MIT, compilação de licenças e regra de só usar componentes livres (#7).
- Skill `asd-ste100` para explicações claras (#9).
- Passo a passo de uso em projeto novo e legado (#11).
- Testes no Linux e no Windows a cada *pull request*.
- `SECURITY.md`, `CONTRIBUTING.md` e este arquivo.
- Perfis de instalação no `adotar-base.py`: `--agente` e `--sem-extras`, lembrados na atualização.
- Exemplo do começo ao fim em `docs/exemplo-de-uso.md`, conferido por teste.
- Modelos de *issue* e de *pull request*, código de conduta e atualização de dependências por
  Dependabot.
- `adotar-base.py --remover`, que tira a base sem apagar o que você alterou.

### Alterado

- Os instaladores passam a só preparar a máquina: mostram os comandos, pedem confirmação e têm
  simulação. No Windows usam `winget`. O guia de replicação antigo foi para o histórico.
- Sem o RTK instalado, o *hook* dele não vai para o projeto.
- Registros de construção da base reunidos em `docs/historico/`.
- Dados privados retirados de relatórios e dados de teste (#10).

### Corrigido

- O instalador do Linux baixava o RTK de um endereço inexistente, instalava um BMad avulso que
  impedia a adoção e parava no primeiro erro contado.
- No Windows, o questionário e o `adotar-base.py` quebravam ou trocavam acentos quando a saída
  era redirecionada, como quando um agente os executa.
- *Hooks* locais do `bmad-loop` não quebram os testes nem vão para o projeto que adota (#8).

### Removido

- Aplicação de exemplo `app/`, que não funcionava, com `tests/`, `modules/`, `Dockerfile`,
  `pyproject.toml` e `.env.example`. Continua no histórico do Git.
