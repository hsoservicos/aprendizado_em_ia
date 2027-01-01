# Análise do Horse, do ecossistema e do Delphi-AI-Developer (2027-01-01)

Base para o especialista em serviços (`bmad-pascal-services`). Conferido em Linux
com Free Pascal 3.2.2, em máquina de 2 CPUs. **Nada foi compilado em Delphi nem
testado em Windows.**

## Horse

| Item | Situação |
|------|----------|
| Repositório | <https://github.com/HashLoad/horse>, MIT |
| Versão analisada | 3.3.18 (2026-12-30), commit `aa8f0d0` |
| Compiladores | Delphi XE7+, FPC (recomendado 3.2.2) |
| Avisos publicados | [GHSA-8x4m-mr77-28vw](https://github.com/HashLoad/horse/security/advisories/GHSA-8x4m-mr77-28vw) (reproduzido na 3.3.17, corrigido na 3.3.18) e [GHSA-q998-mg6f-xv5w](https://github.com/HashLoad/horse/security/advisories/GHSA-q998-mg6f-xv5w) (não reproduzido) |
| Forte | Uma API para vários transportes e formas de execução; roteador, ganchos de ciclo de vida, drenagem no desligamento |
| Atenção | O comportamento muda entre *providers*; limites, TLS e drenagem não são uniformes |

### Medições

| Teste | Resultado |
|-------|-----------|
| N requisições simultâneas de 1 s, *provider* padrão do FPC | cerca de 1 s |
| Mesmo teste, epoll no FPC | N segundos (execução em série) |
| `MaxBodySize` de 1 MB, POST de 4 MB, padrão do FPC | aceito |
| Mesmo teste, epoll | rejeitado |
| `SIGTERM` com requisição em andamento, 3.3.18 | requisição concluída |
| `Listen(porta)` sem *host* | escuta em `0.0.0.0` |

O `doc/epoll.md` descreve um *pool* limitado; no FPC os *handlers* rodam na
*thread* de I/O, porque a unit define `HORSE_EPOLL_SYNCHRONOUS`. O
`doc/compiler-support.md` informa compilador 38.0 para o Delphi 13; o correto é 37.0.

## Projetos ligados

Tabela com licença e cuidados em
`.claude/skills/bmad-pascal-services/references/middlewares.md`. Em resumo:

- Os *middlewares* HashLoad são MIT e pequenos: ler antes de adotar, porque vários
  padrões são permissivos.
- `horse-jwt` 2.0.13 não compilou no FPC 3.2.2 sem ajuste local.
- `GBSwagger` gera Swagger 2.0, só Delphi, e não tem arquivo de licença;
  `horse-provider-crosssocket` também não tem.
- `Boss` (3.0.23) tem binários para Linux.
- O Horse traz cerca de 20 *skills* para agentes em `doc/skills/`. Não foram
  copiadas: alguns exemplos põem segredo no fonte ou devolvem a mensagem de
  exceção ao cliente, e um cita a unit `Horse.BasicAuth` (o nome real é
  `Horse.BasicAuthentication`).

## Clientes HTTP (para integrações)

No FPC 3.2.2, o `TFPHTTPClient` não valida o certificado por padrão, e ligar
`VerifyPeerCert` recusou até o certificado legítimo no teste (OpenSSL 3). Com
`libcurl` os três casos se comportaram como esperado. Detalhes e programa em
`references/consumo.md`.

## Delphi-AI-Developer

<https://github.com/Code4Delphi/Delphi-AI-Developer> (MIT, 2.5.1): *plugin* da IDE
Delphi que conversa com ChatGPT, Gemini, Groq, Mistral e Ollama.

| Pergunta | Resposta |
|----------|----------|
| Acrescenta conhecimento? | Sim: uso real da Open Tools API e os cuidados de integrar IA em ferramenta de desenvolvimento |
| Onde entrou | `bmad-delphi/references/ide-e-ia.md` e capacidade `OT` do agente Delphi |
| Integrar como ferramenta deste repositório? | Não: roda dentro da IDE Delphi, no Windows. Os agentes deste projeto trabalham fora dela |
| Vale para quem usa Delphi? | Pode ajudar, com cuidados: o código e a estrutura do banco são enviados ao serviço de IA escolhido; use conexão de banco **somente leitura**; trate as chaves como legíveis por quem acessa o perfil do Windows |

## O que não foi coberto

- Delphi, Windows (IOCP, HTTP.sys, Windows Service), Delphi Linux64.
- Provedores externos (CrossSocket, mORMot2, ICS, nghttp2), WebSocket, SSE, gRPC e
  HTTP/2: só leitura de documentação.
- Teste de carga e de longa duração.
- As skills novas não passaram por teste de pressão com subagentes.
