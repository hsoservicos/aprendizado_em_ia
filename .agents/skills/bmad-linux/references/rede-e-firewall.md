# Rede, firewall e SSH

## Ler

```bash
ss -tln
ip -brief address
sudo ufw status verbose
```

Porta que escuta em `0.0.0.0` ou `::` aceita conexão de fora; em `127.0.0.1`, só local. Publique só o necessário.

## Risco de perder o acesso

Em sessão remota, antes de mexer em firewall, rede ou SSH:

1. Deixe uma **segunda sessão** aberta.
2. Agende a reversão automática.
3. Aplique, teste com uma conexão **nova** e só então cancele a reversão.

```bash
sudo ufw allow OpenSSH
sudo systemd-run --on-active=300 --unit=reverter-ufw ufw disable
sudo ufw enable
```

Conexão nova funcionou:

```bash
sudo systemctl stop reverter-ufw.timer
```

## SSH

```bash
sudo sshd -t
sudo systemctl reload ssh
```

Valide com `sshd -t` antes de recarregar. Prefira chave a senha. Não desative a senha antes de comprovar que a chave entra.
