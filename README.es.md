# Apoyo y soporte para proyectos nuevos y heredados, con agentes de IA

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

## Empezar

Necesitas Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) y un agente: Claude Code u
OpenCode (ambos exigen una cuenta o una clave del proveedor del modelo).

```bash
# 1. descarga la base una vez
git clone https://github.com/hsoservicos/aprendizado_em_ia.git

# 2. llévala a tu proyecto, nuevo o existente (no se sobrescribe nada tuyo)
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /ruta/del/proyecto --simular   # ensayo
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /ruta/del/proyecto --usuario "Tu Nombre"

# 3. dentro de tu proyecto, describe lo que necesitas
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial

# 4. abre el agente
claude      # primer comando: /bmad
opencode    # primer comando: /bmad-help
```

En Windows, usa `python` en lugar de `python3`. El recorrido completo, con requisitos y
herramientas opcionales: [**Primeros pasos**](_bmad-output/getting-started.md).

## ¿Cuál es tu caso?

| | Proyecto nuevo | Proyecto heredado |
|---|---|---|
| Empieza por | madurar la idea y definir requisitos | confirmar que compila y registrar el contexto |
| Comandos | `/bmad-brainstorming`, `/bmad-agent-pm` (OpenCode: `/bmad-create-prd`) | `/bmad-project-context`, `/bmad-code-review` |
| Después | arquitectura, tareas, construcción, revisión | pruebas del comportamiento actual, cambios pequeños, revisión |

Detalles sin jerga: [Manual de implementación](_bmad-output/implementation-playbook.md).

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
| `app/`, `coolify-tg-relay/` | aplicaciones de la propia base (la adopción no las copia; `app/` no está publicada y tiene defectos abiertos) |

## Documentación

| Documento | Para qué |
|-----------|----------|
| [Primeros pasos](_bmad-output/getting-started.md) | instalar, adoptar y empezar |
| [Manual de implementación](_bmad-output/implementation-playbook.md) | paso a paso para nuevo y heredado |
| [Ciclo de vida](_bmad-output/bmad-project-lifecycle-guide.md) | las cinco fases y la rutina |
| [Orquestadores](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves y CrewAI |
| [Inventario de herramientas](_bmad-output/tools-registry.md) | versiones, rutas e historial |
| [Preparar una máquina](_bmad-output/project-replication-guide.md) | instalación detallada |
| [Publicar con Coolify](_bmad-output/coolify-deploy-guide.md) | despliegue en servidor propio |
| [RTK](_bmad-output/rtk-installation-guide.md) | ahorro de tokens en la terminal |

## Contribuir

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Las skills propias se cambian en los dos árboles (`.claude/skills/` y `.agents/skills/`). No
ejecutes el instalador de BMad 6 dentro de este repositorio: deshace la versión 7 de Claude Code.

## Licencia y créditos

El contenido propio está bajo la [licencia MIT](LICENSE). La regla del proyecto es usar **solo
componentes libres o de código abierto**, con una excepción declarada: Claude Code, el agente
principal, es propietario (OpenCode es la alternativa MIT), y los modelos de IA son servicios de
terceros.

La [**compilación de licencias**](licencas/README.md) (en portugués) enumera lo que se
redistribuye, las dependencias, las herramientas y las excepciones. Este proyecto no es oficial ni
está respaldado por BMad Code, LLC.

Mantenido por **Hsantos**.
