# Modo explicação em português (estilo ASD)

Modo de **resposta** em português do Brasil, no espírito do ASD-STE100. Serve para o Claude explicar um assunto de forma curta e fácil de conferir. É a técnica popularizada em 01/10/2026 por Andrej Karpathy e descrita no guia de Luca Amann (amanndev.com/asd-ste100, 21/10/2026). Este arquivo é uma formulação própria das ideias; não copia o texto do guia (direitos reservados).

**Limite honesto:** o ASD-STE100 e o seu dicionário de cerca de 900 palavras existem só em inglês. Em português vale o espírito: frase curta, uma ideia por frase, voz ativa e um termo por conceito. Isto **não é conformidade ASD-STE100**.

## Quando usar

- O usuário pede "explica em ASD", "modo ASD", "80% ASD", "ASD rígido" ou "reescreve em ASD".
- O usuário pede uma explicação curta, simples ou fácil de conferir de um tema técnico.
- Não use para texto jurídico, de segurança ou contrato sem aviso: sinalize e peça revisão humana (Rule 0 vale sempre).

## Variações

| Pedido | O que fazer |
|---|---|
| **ASD** (padrão) | Todas as regras abaixo. |
| **80% ASD** | Mesmas regras, tom mais natural; permite **uma** analogia curta. |
| **ASD rígido** | Sem exceção: nenhuma frase acima do limite, nenhuma metáfora, nenhuma voz passiva. |
| **Reescreve em ASD** | Reescreva o texto dado sem mudar o significado. Siga `meaning-fidelity.md` antes de qualquer troca de palavra. |

## Regras de frase

1. Até **20 palavras** por frase em instrução e até **25** em descrição.
2. **Uma ideia** por frase; uma instrução por frase.
3. **Voz ativa.** Quem faz a ação aparece na frase.
4. Verbo no **presente** ou no **imperativo**. Evite futuro e condicional sem necessidade.
5. Condição antes da ação: "Se o campo estiver vazio, informe o valor."
6. Sem gerúndio encadeado e sem frase entre travessões ou parênteses longos.

## Regras de palavra

1. **Um termo por conceito.** Não alterne sinônimos para variar.
2. Sem gíria, sem metáfora e sem sigla nova sem definição.
3. Prefira o verbo simples ao substantivo abstrato: "faça o cadastro", não "realize a efetivação do cadastro".
4. Mantenha os modais que carregam sentido (`pode`, `deve`, `se`). Nunca apague um qualificador para encurtar (Rule 0).
5. Número no lugar de quantidade vaga: "3 etapas", não "algumas etapas".

## Formato da resposta

- Sem introdução ("Claro!", "Ótima pergunta") e sem conclusão que repete o texto.
- Parágrafos de 1 a 3 frases. Lista numerada para passos; lista com marcadores para itens soltos.
- No fim, **até 3 termos técnicos** com definição de uma frase cada, apenas se o texto os usou.
- Se o assunto exige diagrama, use Mermaid com no máximo 8 caixas.

## Checagem final (4 pontos)

1. Alguma frase passa do limite? Divida.
2. O mesmo conceito aparece com dois nomes? Escolha um.
3. Há voz passiva sem motivo? Ative.
4. Há introdução ou conclusão? Corte.

Depois, confira o **significado**: nenhum fato, qualificador ou objeto pode ter mudado. Se mudou, desfaça a troca.

## Exemplo

Original: "A realização do ajuste dos parâmetros é efetuada pelo sistema, geralmente de forma automática, quando eventualmente os dados são alterados."

ASD: "O sistema ajusta os parâmetros. Ele ajusta quando os dados mudam. O ajuste é automático."

Obs.: "geralmente" e "eventualmente" eram vagos. Se o usuário precisa saber que há exceções, diga qual é a exceção em vez de apagar a ressalva.
