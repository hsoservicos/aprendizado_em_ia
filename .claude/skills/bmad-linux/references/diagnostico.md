# Diagnóstico (somente leitura)

Comece amplo, depois estreite. Sem `sudo` a saída pode vir incompleta; diga isso em vez de elevar por hábito.

## Estado geral

```bash
bash _bmad-output/scripts/diagnostico-linux.sh
uptime
free -h
df -h
```

## Disco

```bash
df -h /
df -i /
du -xh --max-depth=1 /var 2>/dev/null | sort -h | tail -n 10
journalctl --disk-usage
```

Disco cheio com `df -h` sobrando costuma ser falta de *inodes* (`df -i`).

## Processos e memória

```bash
ps aux --sort=-%mem | head -n 10
ps aux --sort=-%cpu | head -n 10
journalctl -k --no-pager | grep -iE 'out of memory|oom' | tail -n 20
```

## Falhas

```bash
systemctl --failed
journalctl -p err -b --no-pager | tail -n 50
journalctl --since '1 hour ago' --no-pager | tail -n 100
```

## Rede

```bash
ip -brief address
ip route
ss -tln
```

`ss -tlnp` mostra o processo, mas os de outros usuários só com privilégio.

Logs podem conter dados pessoais e segredos: recorte o trecho necessário e não publique.
