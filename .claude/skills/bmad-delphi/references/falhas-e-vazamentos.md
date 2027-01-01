# Falhas e vazamentos no Delphi

Nada desta referência foi compilado aqui. A metodologia está em `bmad-objectpascal`, `references/excecoes-e-vazamentos.md`.

## Exceções

| Ponto | Recurso |
|-------|---------|
| Interface sem tratamento | `Application.OnException` (VCL e FMX) |
| `TThread` | `FatalException`, lido em `OnTerminate`; o objeto pertence à *thread*, não o libere |
| Guardar a exceção para depois | `AcquireExceptionObject`: depois, relance ou libere uma única vez |
| PPL | `EAggregateException`, que pode vir aninhada |
| Acrescentar contexto (2009+) | `Exception.RaiseOuterException`, com a causa em `InnerException` |
| DLL e COM | Não deixe atravessar: devolva código ou use `safecall` |

A pilha (`Exception.StackTrace`) vem vazia sem um provedor: JCL, madExcept ou EurekaLog. Gere o arquivo `.map` detalhado e guarde-o com cada versão publicada.

## Vazamentos

| Ferramenta | Serve para | Como |
|------------|-----------|------|
| `ReportMemoryLeaksOnShutdown := True` (2006+) | Saber se vazou | No `.dpr`, em compilação de depuração |
| [FastMM4](https://github.com/pleriche/FastMM4) completo | Onde foi alocado | `FullDebugMode`, `FastMM_FullDebugMode.dll` ao lado do executável e `.map` detalhado |
| [FastMM5](https://github.com/pleriche/FastMM5) (GPL v3 ou comercial) | Idem, e o que cresce entre dois instantes | `FastMM_EnterDebugMode`; `FastMM_SnapshotDiff` |
| Deleaker (pago) | GDI, USER e *handles* do sistema | FastMM não os enxerga |
| Gerenciador de Tarefas ou `GetGuiResources` | Crescimento de objetos GDI/USER | Antes e depois de repetir a operação |

Não publique com o modo de depuração do FastMM ligado. No Linux64, o Valgrind é o candidato; não foi testado aqui.

## Causas frequentes

- `Create` dentro do `try`, ou sem `try`.
- Componente criado com `Owner` nil e nunca liberado.
- Objeto em `TList` ou `TStringList.Objects` sem dono (use `OwnsObjects`).
- Ciclo entre interfaces, ou método anônimo que captura quem o guarda: use `[weak]` (10.1+).
- Evento ou *notifier* registrado e não removido.
- `TBitmap`, `Canvas` e *handles* GDI sem liberar em laços de desenho.
- A partir do 10.4, objetos em plataformas móveis não têm mais contagem automática: libere como no Windows.

## Entrega

- [ ] Fronteiras com tratamento (interface, *threads*, DLL, serviço)
- [ ] Nenhum `except` vazio
- [ ] Caminhos de erro exercitados
- [ ] Relatório de vazamentos sem itens novos
- [ ] `.map` arquivado com a versão
