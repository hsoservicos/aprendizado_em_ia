# Exemplo do começo ao fim: um legado em Lazarus

Uma loja tem um programa de estoque em Object Pascal que calcula o saldo errado. O exemplo
mostra como levar a base para esse projeto, descrever o que ele precisa e começar o trabalho
com o agente.

Os passos 1 a 3 são reproduzíveis: um teste deste repositório os executa e confere o
resultado. O passo 4 depende do modelo e do agente, por isso mostra **o que pedir e o que
conferir**, não uma resposta pronta.

Antes: prepare a máquina como no [README](../README.pt-BR.md#como-usar-no-seu-projeto).
No Windows, use `python` onde estiver `python3`.

## 1. O projeto

Crie uma pasta `estoque` com o arquivo `estoque.lpr`:

<!-- teste: programa -->
```pascal
program estoque;

{$mode objfpc}{$H+}

var
   Entradas, Saidas, Saldo: Integer;

begin
   Entradas := 10;
   Saidas := 3;
   Saldo := Entradas + Saidas;  // defeito: as saídas deveriam ser subtraídas
   WriteLn('Saldo: ', Saldo);
end.
```

Compilado com `fpc estoque.lpr`, ele mostra `Saldo: 13`; o certo é 7. Num projeto de verdade, faça o commit do que existe e crie um ramo antes de continuar.

## 2. Levar a base

Quem usa só o Claude Code e não precisa das ferramentas de design pode instalar o perfil
mínimo:

```bash
git -C estoque init
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py estoque \
  --agente claude --sem-extras --usuario "Seu Nome"
```

Para o OpenCode, troque `claude` por `opencode`. Sem essas opções, vai tudo.

## 3. Descrever o projeto

```bash
cd estoque
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial
```

Respostas usadas no exemplo, na ordem em que as perguntas aparecem:

<!-- teste: respostas -->
| Pergunta | Assunto | Resposta digitada |
|----------|---------|-------------------|
| `P01` | novo ou legado | `legado` |
| `P03` | problema que resolve | `Controlar o estoque de uma loja` |
| `E01` | primeira entrega | `Corrigir o cálculo do saldo` |
| `L01` | está em produção | `Sim; os dois vendedores da loja` |
| `L02` | fonte e compilação | `Sim; compila no computador do balcão` |
| `L03` | o que não pode mudar | `O formato do arquivo de movimentos` |
| `T01` | linguagens | `Object Pascal (Free Pascal 3.2)` |
| `T02` | IDE | `Lazarus 3` |
| `T03` | plataformas | `Windows` |
| `T10` | sistema dos terminais (`1` = Windows) | `1` |
| `T04` | tipo de entrega (`1` = aplicação desktop) | `1` |
| `Q05` | testes obrigatórios | `Testes do saldo, com FPCUnit` |
| `S01` | dados pessoais | `Não` |
| `S04` | o que pode ir para a IA | `Somente código; nenhum dado de cliente` |

No final, responda **`s`** a *As respostas estão corretas?*.

O arquivo `docs/perfil-do-projeto.md` passa a dizer o que o agente precisa saber. Alguns
trechos do resultado:

<!-- teste: perfil -->
```text
- **Situação:** confirmado
...
- `L03` **O que não pode mudar?** → O formato do arquivo de movimentos _(usuário)_
...
| `bmad-agent-objectpascal` | linguagem Object Pascal: memória, exceções, vazamentos, concorrência, codificação | o projeto usa Object Pascal |
...
2. `/bmad-project-context`: registrar stack e convenções do código existente
3. Diagnóstico com o especialista de tecnologia e compilar com `lazbuild` antes de mudar qualquer coisa
4. `/bmad-code-review`: linha de base de qualidade
5. `/bmad-agent-dev`: mudanças pequenas, uma por vez, com verificação
```

## 4. Trabalhar com o agente

Abra `claude` na pasta `estoque` e siga o roteiro do perfil, uma etapa por vez.

| O que pedir | O que conferir antes de seguir |
|-------------|--------------------------------|
| *"Leia o perfil do projeto, explique o próximo passo e espere minha aprovação."* | Ele citou o que não pode mudar? |
| `/bmad-project-context` | As convenções registradas são mesmo as do código? |
| `/bmad-agent-objectpascal`: *"Faça o diagnóstico sem alterar nada."* | Versão, codificação dos fontes e comando de compilação batem com a sua máquina? |
| `/bmad-agent-dev`: *"Escreva um teste que mostre o saldo errado e só depois corrija."* | O teste falha antes e passa depois? O programa compila? |
| `/bmad-code-review` | Os apontamentos fazem sentido? O `git diff` só tem o que você pediu? |

Faça o commit só depois de compilar e testar na sua máquina.

## Se algo der errado

Como a adoção foi feita em um ramo próprio, descartar o ramo devolve o projeto ao que era.
Também dá para rodar `adotar-base.py estoque --remover`, que apaga só o que não foi alterado.
Relate o problema em uma *issue* deste repositório, sem código nem dados do seu cliente.
