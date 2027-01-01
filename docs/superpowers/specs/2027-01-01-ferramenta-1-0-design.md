# Desenho: a base rumo à versão 1.0

**Data:** 2027-01-01. **Aprovado** na conversa: caminho C, etapas executadas uma a uma.

## Intenção

Uma base de apoio e suporte para desenvolvedores e operadores elaborarem projetos novos e
legados com agentes de IA. Ela deve ser confiável o bastante para ser recomendada a outros.

## Não é objetivo

- Substituir a revisão humana ou garantir a qualidade do que o agente produz.
- Publicar uma aplicação própria: o exemplo `app/` sai da `main` (continua no histórico do Git).

## Caminhos considerados

| Caminho | Ganho | Custo |
|---------|-------|-------|
| A. Apresentação primeiro | rápido e visível | não prova que funciona |
| B. Prova primeiro | credibilidade | os problemas visíveis continuam |
| **C. Confiança, depois prova** (escolhido) | arruma o que se vê e comprova o uso antes da 1.0 | é o caminho mais longo |

## Etapas

1. **Confiança e foco:** CI no Linux e no Windows, documentos de comunidade, retirada do
   `app/`, histórico em `docs/historico/`, proteção da `main` e alertas do Dependabot.
2. **Prova:** piloto em projeto novo e em legado (Delphi ou Lazarus) e um cenário de aceitação
   por especialista próprio.
3. **Facilidade:** instalação por perfil, exemplo do começo ao fim, modelos de *issue* e PR,
   tópicos no GitHub.
4. **Publicação:** versão `v1.0.0`.

## Pronta para a 1.0 quando

- CI aprovado no Linux e no Windows;
- nada quebrado na `main`;
- dois pilotos registrados;
- cada especialista próprio testado em ao menos um cenário;
- instalação, atualização e remoção testadas e documentadas.

## Depende de quem mantém

Um projeto legado para o piloto e uma máquina Windows (etapa 2).
