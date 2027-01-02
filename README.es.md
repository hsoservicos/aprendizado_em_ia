# Apoyo y soporte para proyectos nuevos y heredados, con agentes de IA

[![testes](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml/badge.svg)](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml)

![BMad 7.3.0](https://img.shields.io/badge/BMad%207.3.0-Claude%20Code-blue)
![BMad 6.12.4](https://img.shields.io/badge/BMad%206.12.4-OpenCode-lightgrey)

**Idiomas:** [English](README.md) | [Português Brasil](README.pt-BR.md) | Español

**Este proyecto existe para ayudar a desarrolladores, y a cualquier persona que necesite una
mano, en sus proyectos.** Sirve para quien empieza un proyecto **nuevo** y para quien mantiene o
moderniza un proyecto **heredado** que sigue en marcha. Es una base de apoyo: la llevas a tu
proyecto y los agentes de IA te ayudan a entender, planificar, construir, revisar y documentar,
y las decisiones siguen siendo tuyas.

> Los agentes están configurados para responder en portugués de Brasil, y las guías detalladas
> están escritas en portugués.

## Qué recibes

- **Un cuestionario** que convierte tus necesidades en el perfil del proyecto e indica los
  especialistas que conviene usar. También funciona sin IA, en la terminal.
- **Especialistas** en Object Pascal (Lazarus y Delphi), APIs y servicios en Pascal, Angular,
  Java y en las terminales de Windows y Linux.
- **El método BMad**, desde madurar la idea hasta revisar el código.
- **Guías** para proyectos nuevos y heredados, y reglas de seguridad para operar la terminal.

## Cómo usarlo en tu proyecto

La base **no es tu proyecto**: la descargas una vez y copias sus herramientas dentro de cada
proyecto, nuevo o heredado. En Windows, usa `python` donde diga `python3`.

### Paso 0 — preparar (una vez por máquina)

Instala Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) y un agente (Claude Code u
OpenCode, con cuenta o clave del proveedor del modelo). Después descarga la base:

```bash
git clone https://github.com/hsoservicos/aprendizado_em_ia.git
```

### Paso 1 — llevar la base al proyecto

**Proyecto nuevo:**

```bash
mkdir mi-proyecto
git -C mi-proyecto init
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py mi-proyecto --usuario "Tu Nombre"
```

**Proyecto heredado** (confirma antes que compila o funciona y que no hay cambios sin commit):

```bash
cd /ruta/del/proyecto
git checkout -b adoptar-base
python3 /ruta/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --simular   # ensayo
python3 /ruta/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --usuario "Tu Nombre"
```

No se sobrescribe ningún archivo tuyo. El script muestra lo que conservó; revisa estos casos:

| Si el proyecto ya tiene | Haz esto |
|---|---|
| `CLAUDE.md` | añade una línea con `@AGENTS.md` |
| `AGENTS.md` | copia del `AGENTS.md` de la base las secciones *Versões do BMad por agente*, *Perfil do projeto*, *Operação dos terminais*, *Licenciamento* y *Explicações claras* |
| `.claude/settings.json` | compáralo con el de la base y une lo que quieras |
| `_bmad/` (ya usa BMad) | el script **se niega**: actualiza con el propio BMad |

Revisa con `git status` y haz el commit. Así, deshacer la adopción es revertir un commit.

#### Instalar solo lo que usa

| Opción | Efecto | Archivos |
|---|---|---|
| (ninguna) | todo: Claude Code y OpenCode | 1174 |
| `--agente claude` | solo lo que usa Claude Code | 589 |
| `--agente opencode` | solo lo que usa OpenCode | 642 |
| `--sem-extras` | sin Impeccable (diseño) ni Waves (loop de BMad 6) | — |

La instalación mínima es `--agente claude --sem-extras` (522 archivos) u
`--agente opencode --sem-extras` (466). La elección queda guardada en
`licencas-da-base/instalacao.json`: al actualizar se mantiene, y `--agente todos --extras`
vuelve a la completa.

¿Quiere ver un caso completo antes? [**Ejemplo de principio a fin**](docs/exemplo-de-uso.md)
(en portugués).

### Quitar la base

```bash
python3 /ruta/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /ruta/del/proyecto --remover --simular
python3 /ruta/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /ruta/del/proyecto --remover
```

Borra solo lo que la adopción creó y usted **no** cambió; lo modificado queda y se lista. Vale
para instalaciones hechas desde esta versión; las anteriores se deshacen con Git.

### Paso 2 — describir lo que necesita el proyecto

Dentro de la carpeta de **tu** proyecto (las preguntas están en portugués):

```bash
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial
```

| En la pregunta | Qué hacer |
|---|---|
| No entiendo | escribe `?` para ver la explicación |
| Hay una sugerencia | `Enter` la acepta |
| Todavía no lo sé | `Enter` la salta; queda `pendente` |
| Al final: *As respostas estão corretas? (s/N)* | responde **`s`** (sí); solo `Enter` deja el perfil pendiente |

No escribas contraseñas, tokens ni datos personales. El resultado es
`docs/perfil-do-projeto.md`, con los **especialistas recomendados** y una hoja de ruta. Luego usa
`--atualizar` (completar), `--validar` (¿falta algo?) y `--especialistas` (revisar).

### Paso 3 — trabajar con el agente

Abre `claude` u `opencode` en la carpeta del proyecto. La primera vez, Claude Code pide confiar
en la carpeta: revisa lo que entró antes de aceptar.

| Etapa | Proyecto nuevo (Claude Code) | Proyecto heredado (Claude Code) | En OpenCode |
|---|---|---|---|
| Empezar | `/bmad` | `/bmad-project-context` | `/bmad-help` |
| Entender | `/bmad-brainstorming` | `/bmad-code-review` (como está hoy) | los mismos |
| Planificar | `/bmad-agent-pm`, `/bmad-agent-architect`, `/bmad-agent-po` | pruebas del comportamiento actual | `/bmad-create-prd`, `/bmad-architecture`, `/bmad-create-epics-and-stories` |
| Construir | `/bmad-agent-dev` | `/bmad-agent-dev`, un cambio cada vez | `/bmad-build` |
| Revisar | `/bmad-code-review` | `/bmad-code-review` | `/bmad-code-review` |

Ejemplo de qué decir: *"Lee el perfil del proyecto, explica el siguiente paso y espera mi
aprobación antes de cambiar archivos."* Heredado en Delphi u Object Pascal: empieza por
`/bmad-agent-delphi`.

### Actualizar después

```bash
git -C /ruta/aprendizado_em_ia pull
python3 /ruta/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /ruta/del/proyecto
```

Esto añade lo **nuevo**. Un archivo que ya existe no se reemplaza: para recibir la versión nueva,
bórralo en tu proyecto, ejecuta de nuevo y compara con `git diff`.

Requisitos opcionales y solución de problemas: [**Primeros pasos**](_bmad-output/getting-started.md).
Recorrido sin jerga: [Manual de implementación](_bmad-output/implementation-playbook.md).

## Agentes

| | Claude Code (principal) | OpenCode |
|---|---|---|
| BMad | 7.3.0 | 6.12.4 |
| Skills | `.claude/skills/` | `.agents/skills/` |
| Empezar | `/bmad` | `/bmad-help` |
| Bucle sin supervisión | `bmad-loop` (experimental) | no hay |

FreeBuff es un agente secundario: no lo uses en código privado, porque el servicio puede usar el
contenido para anuncios y entrenamiento. Equivalencia de comandos entre versiones:
[`AGENTS.md`](AGENTS.md).

## Especialistas

| Tema | Comando |
|------|---------|
| Object Pascal (Lazarus/Free Pascal como base por defecto) | `/bmad-agent-objectpascal` |
| Delphi 7 a 13, VCL y FireMonkey | `/bmad-agent-delphi` |
| APIs REST y servicios en Pascal (Horse), Windows y Linux | `/bmad-agent-pascal-services` |
| Angular 21 | `/bmad-agent-angular21` |
| Java 21 | `/bmad-agent-java21` |
| Terminal de Windows | `/bmad-agent-windows` |
| Terminal de Linux | `/bmad-agent-linux` |
| Explicaciones claras, diagramas y videos al estilo [ASD-STE100](.claude/skills/asd-ste100/references/processo.md) | `/asd-ste100` |

## Antes de confiar

- Los agentes ejecutan comandos y modifican archivos. Trabaja en una rama, lee lo que proponen y
  no les entregues contraseñas, tokens ni datos de clientes.
- Ante un comando con `sudo`, elevado o destructivo, la regla de la base es explicar y esperar
  tu aprobación.
- **Aún sin probar:** `bmad-loop` solo se validó hasta la simulación (`--dry-run`); los scripts
  de Windows y el de adopción se comprobaron en Linux, sin ejecutarlos en Windows.

## Qué hay en el repositorio

| Ruta | Contenido |
|------|-----------|
| `.claude/`, `.agents/`, `.opencode/` | skills y configuración de cada agente |
| `AGENTS.md`, `CLAUDE.md` | reglas que leen los agentes |
| `_bmad/` | motor de BMad y configuración |
| `_bmad-output/` | guías, informes y scripts |
| `coolify-tg-relay/` | aplicación de la propia base (la adopción no la copia) |
| `docs/historico/` | registros de cómo se construyó la base (la adopción no los copia) |

## Documentación

| Documento | Para qué |
|-----------|----------|
| [Primeros pasos](_bmad-output/getting-started.md) | instalar, adoptar y empezar |
| [Manual de implementación](_bmad-output/implementation-playbook.md) | paso a paso para nuevo y heredado |
| [Ciclo de vida](_bmad-output/bmad-project-lifecycle-guide.md) | las cinco fases y la rutina |
| [Orquestadores](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves y CrewAI |
| [Inventario de herramientas](_bmad-output/tools-registry.md) | versiones, rutas e historial |
| [Preparar una máquina](_bmad-output/scripts/README.md) | instalación detallada |
| [Publicar con Coolify](_bmad-output/coolify-deploy-guide.md) | despliegue en servidor propio |
| [RTK](_bmad-output/rtk-installation-guide.md) | ahorro de tokens en la terminal |

## Contribuir

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Las skills propias se cambian en los dos árboles (`.claude/skills/` y `.agents/skills/`). No
ejecutes el instalador de BMad 6 dentro de este repositorio: deshace la versión 7 de Claude Code.

Reglas completas en [CONTRIBUTING.md](CONTRIBUTING.md) (en portugués), fallos de seguridad en
[SECURITY.md](SECURITY.md) y cambios en [CHANGELOG.md](CHANGELOG.md).

## Licencia y créditos

El contenido propio está bajo la [licencia MIT](LICENSE). La regla del proyecto es usar **solo
componentes libres o de código abierto**, con una excepción declarada: Claude Code, el agente
principal, es propietario (OpenCode es la alternativa MIT), y los modelos de IA son servicios de
terceros.

La [**compilación de licencias**](licencas/README.md) (en portugués) enumera lo que se
redistribuye, las dependencias, las herramientas y las excepciones. Este proyecto no es oficial ni
está respaldado por BMad Code, LLC.

Mantenido por **Hsantos**.
