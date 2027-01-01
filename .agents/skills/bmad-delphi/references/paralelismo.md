# Paralelismo no Delphi

Nada desta referência foi compilado aqui. Confirme assinaturas no fonte da RTL da versão alvo. Os fundamentos (regras, filas, processos) estão em `bmad-objectpascal`, `references/concorrencia.md`.

## O que usar

| Necessidade | Opção |
|-------------|-------|
| Trabalho longo e contínuo, com ciclo de vida próprio | Classe derivada de `TThread` |
| Tarefa pontual, resultado futuro | PPL (XE7+): `TTask.Run`, `TTask.Future<T>` |
| Laço de cálculo | `TParallel.For` |
| Delphi anterior ao XE7, *pipelines* e canais | [OmniThreadLibrary](https://github.com/gabr42/OmniThreadLibrary) (BSD; a 3.09 é só Windows, do 2007 ao 13, sem FMX) |

## PPL

- **Exceção:** quem espera (`Wait`, `WaitForAll`, `TParallel.For`) recebe `EAggregateException` com as falhas em `InnerExceptions`. Tarefa que ninguém espera perde o erro: capture dentro dela.
- **Cancelamento é cooperativo:** `Cancel` não interrompe o código; o corpo verifica e sai.
- **`TParallel.For`** com muito trabalho por item; para itens pequenos, agrupe em blocos ou use laço simples.
- **Pool:** o global é compartilhado pela aplicação inteira. Para esperas longas ou limite próprio, crie um `TThreadPool` uma vez, reutilize e libere no fim. Há relatos de comunidade de limite máximo não respeitado em versões 12: meça.
- Não espere, dentro de uma tarefa, por outra que precisa do mesmo *pool* já cheio.

## Interface (VCL e FMX)

```pascal
procedure TFormPrincipal.CalcularClick(Sender: TObject);
begin
   BotaoCalcular.Enabled := False;
   FTarefa := TTask.Run(
      procedure
      var
         Total: Integer;
         Erro: string;
      begin
         Total := 0;
         Erro := '';
         try
            Total := CalcularTotal; // não toca na tela
         except
            on E: Exception do
               Erro := E.ClassName + ': ' + E.Message;
         end;
         TThread.Queue(nil,
            procedure
            begin
               BotaoCalcular.Enabled := True;
               if Erro = '' then
                  LabelTotal.Caption := Total.ToString
               else
                  AvisarFalha(Erro);
            end);
      end);
end;
```

- O formulário **não pode ser destruído** com a tarefa pendente: o código enfileirado o acessaria. Impeça no `OnCloseQuery`, ou cancele, espere e só então feche, com um sinal que o código enfileirado confira.
- Nunca espere a tarefa na principal se ela usa `Synchronize`.
- Em FMX móvel, trabalho em segundo plano pode ser suspenso pelo sistema.

## Estado compartilhado

- `TInterlocked` e `AtomicIncrement` para contadores; `TMonitor` ou `TCriticalSection` para o resto.
- `TLightweightMREW` (10.4.1+) para muitos leitores; adquirir a escrita duas vezes na mesma *thread* [trava no Windows](https://docwiki.embarcadero.com/Libraries/Athens/en/System.SyncObjs.TLightweightMREW).
- `TThreadedQueue<T>` para produtor e consumidor; dimensione e chame `DoShutDown` ao encerrar.

## Banco de dados

[FireDAC](https://docwiki.embarcadero.com/RADStudio/Sydney/en/Multithreading_(FireDAC)): uma conexão, e suas consultas, por *thread*. Use definição com `Pooled=True` e crie o `TFDConnection` dentro da *thread*.

## Multiprocessamento

| Plataforma | Caminho |
|------------|---------|
| Windows | `CreateProcess`, `WaitForSingleObject` com tempo limite, `GetExitCodeProcess`; *Job Object* para encerrar a árvore de filhos; *named pipes* ou arquivo mapeado para trocar dados |
| Linux64 | Units `Posix.*`; confira o que a versão declara |
| Várias | [VSoft.Process](https://github.com/VSoftTechnologies/VSoft.Process) (XE2+) |

Feche os *handles* de processo e de *thread* devolvidos pelo `CreateProcess`. Em máquinas com mais de 64 processadores lógicos, confirme quantos a sua versão realmente usa.

## Desempenho

1. Meça com o *profiler* antes de paralelizar.
2. Alocação intensa em muitas *threads* disputa o gerenciador de memória. Reduza alocações; se ainda pesar, avalie o [FastMM5](https://github.com/pleriche/FastMM5) (Windows; GPL v3 ou licença comercial).
3. Evite duas *threads* escrevendo em posições vizinhas de memória em laços apertados.
4. Informe o ganho medido, a máquina e o número de *threads*.
