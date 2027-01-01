# Arquivos e permissões

## Apagar: liste, confira, só então apague

```bash
alvo="$(realpath -- ./pasta-temporaria)"
echo "$alvo"
find "$alvo" -mindepth 1 | head -n 20
find "$alvo" -mindepth 1 | wc -l
```

Depois de a pessoa confirmar:

```bash
rm -r -- "${alvo:?}"
```

`${alvo:?}` aborta se a variável estiver vazia. Nunca `rm -rf "$VAR/"` nem `rm -rf` com curinga não conferido.

## Copiar antes de editar

```bash
cp -a arquivo.conf "arquivo.conf.$(date +%Y%m%d-%H%M%S).bak"
diff -u arquivo.conf.anterior arquivo.conf
```

Em `/etc`, use `sudoedit`; para o `sudoers`, somente `sudo visudo`. A cópia de um arquivo com segredo precisa da mesma permissão do original.

## Permissões

```bash
stat -c '%a %U:%G %n' arquivo
chmod 600 arquivo-com-segredo
namei -l /caminho/completo/do/arquivo
```

- Segredo: `600`. Pasta privada: `700`.
- Nunca `777`. Se "só funciona com 777", o dono ou o grupo está errado.
- `chmod -R` e `chown -R` são difíceis de desfazer: salve antes com `getfacl -R pasta > permissoes.acl`.

## Discos e partições

`mkfs`, `fdisk`, `parted`, `dd` e `wipefs` apagam dados. Confirme o dispositivo com `lsblk -f`, mostre o resultado à pessoa e exija cópia verificada.
