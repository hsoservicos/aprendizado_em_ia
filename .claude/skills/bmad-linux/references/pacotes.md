# Pacotes

## Antes de mexer (sem privilégio)

```bash
apt list --upgradable
apt-cache policy nome-do-pacote
apt-get -s install nome-do-pacote
apt-get -s upgrade
```

Leia a simulação inteira. Linhas `Remv` são remoções: se houver alguma que você não esperava, pare.

Em RHEL e derivados: `dnf check-update`, `dnf info nome-do-pacote`, `dnf install --assumeno nome-do-pacote`.

## Instalar (privilegiado: mostrar e esperar aprovação)

```bash
sudo apt-get update
sudo apt-get install -y nome-do-pacote
```

## Reinícios automáticos

No Ubuntu, o `needrestart` roda ao fim do `apt` e **pode reiniciar serviços que você não pediu**. Avise antes. Para apenas listar, sem reiniciar:

```bash
sudo env NEEDRESTART_MODE=l apt-get install -y nome-do-pacote
```

Depois, confira:

```bash
systemctl --failed
test -f /var/run/reboot-required && echo "reinício pendente" || echo "sem reinício"
```

Reiniciar a máquina é decisão da pessoa, com hora marcada.

## Cuidados

| Situação | Faça | Não faça |
|----------|------|----------|
| Trava do `apt` ocupada | Espere ou veja quem usa | Apagar arquivos de trava |
| Instalação interrompida | `sudo dpkg --configure -a`, com aprovação | Repetir com opções `--force-*` |
| Remover pacote | Simular `apt-get -s remove` e ler as dependências | `purge` ou `autoremove` sem ler a lista |
| Repositório de terceiros | Chave em `/etc/apt/keyrings` e `signed-by` | `trusted=yes`, `apt-key` |
| Versão importa ao projeto | Fixar (`apt-mark hold`) e registrar | Atualizar tudo junto com uma correção |
