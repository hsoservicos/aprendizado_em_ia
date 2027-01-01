# Middlewares do Horse

## Antes de adicionar

1. Leia o fonte. A maioria é uma unit curta, e o comportamento padrão nem sempre é o seguro.
2. Confira licença, versão, suporte ao compilador alvo e última manutenção.
3. Fixe a versão (`boss.json` com `boss-lock.json` versionado, ou cópia do fonte).
4. Escreva um teste negativo para o que ele promete impedir.

## Ecossistema (conferido em 2027-01-01)

| Pacote | Função | Licença | Cuidado |
|--------|--------|---------|---------|
| `jhonson` | JSON no corpo e na resposta | MIT | Registre antes de quem lê ou envia JSON |
| `horse-cors` | CORS | MIT | O padrão é permissivo: informe as origens |
| `horse-basic-auth` | HTTP Basic | MIT | Só sobre TLS; aceite a credencial só no cabeçalho |
| `horse-jwt` | Validação de JWT | MIT | A versão 2.0.13 não compila no FPC 3.2.2; ver `seguranca.md` |
| `handle-exception` | Exceção em resposta HTTP | MIT | Pode devolver a mensagem interna ao cliente |
| `horse-logger` | Log de acesso | MIT | Os dados entregues ao *provider* incluem `Authorization`, *cookie* e corpo |
| `horse-compression`, `horse-octet-stream` | Compressão, binários | MIT | Imponha limite de tamanho |
| `horse-rate-limit` (terceiro) | Limite de requisições | Apache-2.0 | Identificação do cliente atrás de proxy (abaixo) |
| `horse-helmet`, `horse-request-id`, `horse-schema-validation` (terceiros) | Cabeçalhos, correlação, validação | Apache-2.0 | Confira a configuração padrão |
| `GBSwagger` (terceiro) | Documentação da API | sem arquivo de licença | Gera Swagger 2.0; só Delphi |

Pacotes sem arquivo de licença não concedem permissão de uso: confirme com o autor antes de distribuir.

## Regras que valem para qualquer um

- **Ordem:** identificador de correlação → log → tratamento de erro → CORS → limites → autenticação → autorização → corpo → rota.
- **Interromper a cadeia:** responda e lance `EHorseCallbackInterrupted` (ou use o encerramento explícito do `Res`). Não dependa só de deixar de chamar `Next`.
- **Erros:** escreva seu próprio tratamento, que registra o detalhe e devolve um corpo genérico. Não envie `E.Message` ao cliente.
- **CORS:** lista explícita de origens; origem refletida com credenciais entrega a sessão a qualquer site. CORS não é autenticação.
- **IP do cliente:** `X-Forwarded-For` é escrito por quem quiser. Use apenas o valor que o **seu** proxy acrescentou (o último da lista), ou configure o proxy para sobrescrever o cabeçalho.
- **Configuração por rota:** se duas áreas usam o mesmo *middleware* com segredos ou regras diferentes, teste o cruzamento: a credencial de uma precisa ser recusada na outra. Muitos guardam configuração global.
- **Estado compartilhado** (contadores, *cache*): proteja; lembre que cada instância do serviço tem o seu.
