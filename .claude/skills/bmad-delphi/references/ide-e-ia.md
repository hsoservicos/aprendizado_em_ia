# Extensões da IDE e recursos de IA

Nada desta referência foi compilado aqui. A lista de interfaces vem da leitura do [Delphi-AI-Developer](https://github.com/Code4Delphi/Delphi-AI-Developer) (MIT), útil como exemplo de *expert*; confirme cada API no `ToolsAPI.pas` da versão alvo.

## Open Tools API

Um *expert* é um pacote de projeto (`requires designide`) ou uma DLL carregada pela IDE. A unit central é `ToolsAPI`.

| Necessidade | Interfaces |
|-------------|-----------|
| Ponto de entrada e serviços | `procedure Register`, `BorlandIDEServices`, `IOTAWizard`, `IOTAServices` |
| Projeto e arquivos abertos | `IOTAModuleServices`, `IOTAModule`, `IOTAProject`, `IOTAProjectGroup` |
| Editor | `IOTAEditorServices`, `IOTASourceEditor`, `IOTAEditBuffer`, `IOTAEditView` |
| Atalhos e menus | `IOTAKeyboardServices`, `IOTAKeyContext`, `INTAServices`, `IOTAProjectManager` |
| Eventos | `IOTAIDENotifier`, `IOTAEditorNotifier`, `INTAEditViewNotifier` |
| Aparência | `IOTAIDEThemingServices`, para respeitar o tema claro/escuro |
| Mensagens e compilação | `IOTAMessageServices`, `IOTACompileServices` |

Regras:

1. Todo `AddNotifier` guarda o índice e tem o `RemoveNotifier` correspondente, inclusive na descarga do pacote. *Notifier* órfão derruba a IDE.
2. Nenhuma exceção escapa de um retorno chamado pela IDE.
3. Rede e trabalho demorado fora da *thread* principal; volte com `TThread.Queue` ou `Synchronize`, e trate o fechamento da IDE durante a chamada.
4. Interfaces e assinaturas mudam entre versões: isole por `{$IF CompilerVersion ...}` e teste em cada uma.
5. Teste instalando em uma IDE de desenvolvimento, não na de trabalho.

## IA dentro de ferramentas e aplicações

| Tema | Regra |
|------|-------|
| O que sai da máquina | Código, esquema e dados vão para um terceiro. Obtenha autorização, diga o que é enviado e ofereça modelo local para o que não pode sair |
| Banco | Envie o esquema necessário, não linhas. Dado pessoal não entra no *prompt* (LGPD) |
| Chaves | Credential Manager ou DPAPI, não texto no registro ou `.ini`. Ofuscação por troca de caracteres não é criptografia |
| JSON | Monte com `System.JSON`; concatenar texto quebra com aspas, tabulação e quebra de linha |
| Resposta do modelo | É entrada não confiável: não compile, execute ou grave sem a pessoa ver |
| SQL gerado | Nunca execute automaticamente. Usuário somente leitura ou transação desfeita, mais confirmação |

Sobre SQL: não confie em detectar comando perigoso **depois**. No FireDAC, `Open` com um `DELETE` [executa o comando e só então acusa](https://docwiki.embarcadero.com/RADStudio/Sydney/en/TFDQuery,_TFDStoredProc_and_TFDUpdateSQL_Questions) que não há conjunto de resultados; com confirmação automática, a alteração já foi gravada. A proteção está na permissão do usuário do banco.

Texto vindo de arquivo, banco ou site pode conter instruções para o modelo: não dê a ele ações que o usuário não daria ao autor daquele texto.
