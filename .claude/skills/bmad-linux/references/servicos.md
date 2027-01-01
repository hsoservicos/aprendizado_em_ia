# Serviços (systemd)

## Ler

```bash
systemctl status nome.service --no-pager
systemctl cat nome.service
systemctl is-enabled nome.service
journalctl -u nome.service -n 100 --no-pager
```

## Alterar (privilegiado)

```bash
systemd-analyze verify /etc/systemd/system/nome.service
sudo systemctl daemon-reload
sudo systemctl restart nome.service
systemctl is-active nome.service
journalctl -u nome.service --since '2 minutes ago' --no-pager
```

- Reiniciar derruba conexões: diga quem é afetado e escolha a hora.
- Valide a configuração do próprio serviço antes (`nginx -t`, `sshd -t`, `testparm -s`).
- Guarde a unidade anterior para voltar.
- `enable` muda o que sobe no *boot*; `start` só o agora. Diga qual está pedindo.

Serviço do projeto: usuário próprio sem *shell*, nunca `root`; `Restart=on-failure`. Para serviços em Object Pascal, use `bmad-pascal-services`, `references/implantacao.md`.

## Do seu usuário (sem `sudo`)

```bash
systemctl --user status nome.service --no-pager
journalctl --user -u nome.service -n 50 --no-pager
```
