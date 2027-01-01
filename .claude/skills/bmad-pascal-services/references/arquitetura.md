# Arquitetura

## Comece pelo monólito modular

Microsserviço custa rede, implantação, observabilidade e consistência eventual. Só separe quando houver motivo concreto:

| Motivo válido | Motivo fraco |
|---------------|--------------|
| Partes com escala muito diferente | "É mais moderno" |
| Equipes que precisam publicar sem se coordenar | O fonte está grande |
| Isolamento de falha ou de dado sensível exigido | Quero trocar de linguagem um dia |
| Componente preso a Windows (COM, DLL 32 bits, driver) ao lado de serviço em Linux | — |

Antes de separar, dê aos módulos fronteiras no próprio código: cada módulo expõe uma interface, tem suas tabelas e não consulta as dos outros.

## Camadas

```
HTTP (rotas, middlewares)  →  caso de uso  →  domínio  ←  repositórios e clientes externos
```

- O *handler* traduz HTTP: lê, valida, chama o caso de uso e devolve status e corpo. Nada de SQL nem regra de negócio.
- O caso de uso recebe interfaces (repositório, relógio, cliente externo) pelo construtor. Isso permite testar sem servidor nem banco.
- Uma única raiz de composição, no programa principal, cria as implementações.
- `THorseRequest` e `THorseResponse` não passam da camada HTTP.

## Comunicação entre serviços

| Forma | Use quando | Cuidado |
|-------|-----------|---------|
| HTTP síncrono | O chamador precisa da resposta agora | Tempo limite, falha em cascata |
| Mensagem/fila | Pode processar depois | Entrega repetida: consumidor idempotente |
| *Outbox* no banco | Gravar e avisar sem perder nem inventar evento | Veja `dados.md` |

Cada serviço é dono dos seus dados. Banco compartilhado entre serviços recria o acoplamento que se queria remover.

## Doze fatores, no que importa aqui

Configuração por ambiente; log na saída padrão; processo sem estado local (sessão e arquivos fora dele); desligamento limpo; mesmo binário em homologação e produção.
