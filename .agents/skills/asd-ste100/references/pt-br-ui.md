# ASD-STE100 aplicado a texto de UI em português do Brasil

Adaptação local (não oficial) das regras STE para **texto de interface em PT-BR** — labels, botões, mensagens, estados vazios, ajuda e microcopy de formulário.

## Escopo e limites

- **O dicionário STE (~900 palavras em inglês) NÃO se aplica literalmente ao português.** As regras de vocabulário (seções 1–2 da Parte 1) são específicas do inglês controlado. Aqui elas viram **disciplina de terminologia**: um nome por coisa, consistente em toda a interface.
- O que **transfere** para PT-BR: estrutura de frases, voz ativa, limites de tamanho, condições primeiro, listas verticais, eliminação de vagação e adjetivos subjetivos, nominalizações → verbos, consistência de termos e o **Rule 0 (Significado > Vocabulário)**.
- Isto **não** é conformidade STE. Conformidade STE só existe em inglês contra o dicionário oficial (asd-ste100.org, Issue 9). Este arquivo é a "disciplina STE" traduzida para copy de UI.
- **Rule 0 permanece:** nunca trocar um fato, qualificador ou objeto por obediência a regra de vocabulário. Em UI isso aparece como: não trocar o termo do domínio por um sinônimo "mais simples" se isso mudar o sentido para o usuário.

## Classificação do texto de UI

| Tipo | Exemplos | Limite orientador |
|---|---|---|
| **Procedural** (instrução) | botões, passos de formulário, ações | frase curta, imperativo/infinitivo, **uma ação por frase**, ≤ ~20 palavras |
| **Descritivo** (explicação) | estados vazios, tooltips, textos de ajuda, resumos | ≤ ~25 palavras, um tópico por parágrafo, voz ativa |

Não misturar instrução e explicação na mesma frase de UI (ex.: botão que também justifica o clique).

## Mapeamento das 9 seções (53 regras) para UI PT-BR

1. **Palavras** → **Terminologia única.** Um nome por conceito (tabela abaixo). Evitar sinônimos alternados ("cliente"/"usuário" para a mesma coisa). Sem grafias alternativas ("Ordem de Serviço" sempre com a mesma forma). Não usar anglicismos quando existe termo consagrado do domínio — mas nunca trocar o termo oficial do domínio por "palavra mais simples" (Rule 0).
2. **Substantivos compostos** → clusters de até ~3 palavras sem ambiguidade ("Ordem de Serviço", "Tipo de Serviço", "Conta a Pagar"). Se ficar pesado ou ambíguo, separar com preposição ("dados do cliente", não "dados-de-cliente" nem "dados de de cliente"). **Teto, não alvo:** não quebrar compostos legais.
3. **Verbos** → **Formas verbais simples e consistentes.** Escolher UM padrão de label e manter: **infinitivo** para botões ("Salvar", "Excluir", "Criar") — é o padrão mais comum em PT-BR. Voz ativa sempre. Sem progressivo abusivo ("Salvando…" só como estado de carregamento). Equivalentes dos modais: `pode` = possibilidade, `deve` = obrigação — **nunca apagar** um modal do original para "simplificar" (Rule 0: "pode" e "deve" carregam sentido). Em erros/estados: "Você pode tentar de novo" (não apagar o "pode").
4. **Frases** → frase curta. **Uma instrução por frase** em ações e mensagens. Condição **antes** da ação: "Se o e-mail já existir, entre com a senha." Listas verticais para sequências (checklists de OS). Artigos corretos ("um cadastro", mas "os dados", "a assinatura").
5. **Escrita descritiva** → estados vazios, tooltips, textos de ajuda: um tópico por bloco, frase de abertura com o assunto, variar o comprimento (nem toda frase no mesmo frame "O sistema…").
6. **Escrita procedural** → imperativo/infinitivo, uma ação por frase, sem narração. Ex.: "Abra a OS. Registre a visita." (não "Após a abertura da OS, realize o registro da visita").
7. **Instruções de segurança** → níveis **ATENÇÃO / CUIDADO / NOTA** (equivalentes de WARNING/CAUTION/NOTE), sempre começando com comando ou condição claros. Texto legal/segurança não reescrever por conta própria — sinalizar.
8. **Pontuação e contagem** → limites de palavras por frase; listas com pontuação consistente; evitar travessões e parênteses em copy curta.
9. **Boas práticas** → terminologia consistente; construções simples **mas não idênticas**; acurácia acima de vocabulário (Rule 0).

## Padrões de copy de UI (checklist rápido)

- **Botão:** verbo no infinitivo, sem pontuação, ≤ 3 palavras ("Criar ordem de serviço").
- **Mensagem de erro:** campo + problema + ação ("Informe um e-mail válido." / "Essa OS já está concluída. Reabra-a para editar.").
- **Estado vazio:** o que falta + ação ("Nenhum cliente ainda. Cadastre o primeiro cliente.")
- **Confirmação destrutiva:** objeto + consequência + ação ("Excluir este cliente? Os dados ficam indisponíveis. Confirme para excluir.")
- **Evitar:** quantificadores vagos ("vários", "alguns", "aproximadamente" → número ou "mais de um"); adjetivos subjetivos ("fácil", "simples", "rápido" como promessa); nominalizações abstratas ("realização do cadastro" → "faça o cadastro"); passivo sem agente em ação do usuário.
- **Nunca (Rule 0):** trocar o termo do domínio, remover qualificador ("pode"/"deve"/"se") ou apagar objeto do verbo para a frase ficar "mais curta".

## Tabela de terminologia do projeto

Um nome por coisa; use o mesmo nome em rótulo, erro, ajuda e tabela. Monte a tabela do seu
projeto e confirme com o responsável antes de mudar um termo já aprovado.

| Conceito | Nome único | Evitar |
|---|---|---|
| Quem compra o produto | **cliente** | "consumidor", "usuário" |
| Quem opera o sistema | **colaborador** | "funcionário", "equipe" |
| Entrar no sistema | **Entrar** / **Sair** | "login" como verbo |

## Proveniência

Camada em português do Brasil sobre a skill `asd-ste100` (MIT). Não é conformidade STE nem tem
vínculo com a ASD. Ao atualizar a skill de origem, reavalie este arquivo antes de sobrescrever.
