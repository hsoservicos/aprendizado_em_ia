# Implantação em Windows e Linux

As unidades e comandos abaixo são modelos: teste na máquina de homologação.

## Regras comuns

- Serviço sem privilégio de administrador ou `root`.
- Configuração por ambiente ou arquivo fora da pasta do binário; segredo fora do repositório.
- Escute em `127.0.0.1` atrás de proxy reverso, que cuida de TLS, limite de corpo e limite de taxa.
- Parada limpa: parar de aceitar, terminar o que está em andamento, fechar recursos.
- Publique com plano de volta à versão anterior.

## Linux: systemd

```ini
[Unit]
Description=API de pedidos
After=network-online.target
Wants=network-online.target

[Service]
ExecStart=/opt/pedidos/pedidos
Environment=PORT=9000
DynamicUser=yes
StateDirectory=pedidos
LoadCredential=db_senha:/etc/pedidos/db_senha
Restart=on-failure
TimeoutStopSec=30
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
```

- O `systemd` envia `SIGTERM` e, após `TimeoutStopSec`, `SIGKILL`. A drenagem precisa caber nesse prazo.
- Não use `fork` próprio: o serviço roda em primeiro plano (`Type=simple`).

## Windows Service

- Delphi: *Service Application* (`TService`). Registre as rotas em `OnCreate`, ligue em `OnStart` sem bloquear e desligue em `OnStop` com `StopListenGraceful`.
- FPC: `daemonapp`; chame `THorse.Listen` em uma *thread*, porque bloqueia.
- O tratador de controle precisa [retornar em até 30 segundos](https://learn.microsoft.com/en-us/windows/win32/services/service-control-handler-function); parada longa vai para outra *thread*, informando `SERVICE_STOP_PENDING`.
- Conta: [virtual](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts) (`NT SERVICE\NomeDoServico`) em servidor único; gMSA em vários servidores. Não use `LocalSystem`.

```bat
sc.exe create Pedidos binPath= "C:\Servicos\pedidos\pedidos.exe" start= auto
sc.exe config Pedidos obj= "NT SERVICE\Pedidos"
sc.exe failure Pedidos reset= 86400 actions= restart/5000/restart/5000/restart/60000
```

- HTTP.sys exige reservar a URL para a conta do serviço (`netsh http add urlacl url=... user=...`). Não libere para "Todos".
- IIS: hospede como ISAPI (só Delphi) ou use o IIS como proxy reverso do serviço.

## Proxy reverso (nginx)

```nginx
location /api/ {
    proxy_pass http://127.0.0.1:9000/;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto $scheme;
    client_max_body_size 1m;
    proxy_read_timeout 30s;
}
```

## Contêiner (Linux)

- Compile fora ou em estágio próprio; a imagem final leva o binário e só as bibliotecas que ele carrega (`ldd`, mais as abertas em execução, como OpenSSL ou `libcurl`).
- Usuário sem privilégio; `STOPSIGNAL SIGTERM`; forma `ENTRYPOINT ["/app/pedidos"]`, para o sinal chegar ao processo.
- Dentro do contêiner, escute em `0.0.0.0` e publique a porta apenas no proxy.
- Imagem base com versão fixada e reconstruída a cada correção de segurança.
- Delphi Linux64 exige compilar com o Delphi (PAServer); o contêiner só executa o binário.
