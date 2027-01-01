# Processo de explicação em ASD: cinco etapas

Use para entender um assunto e para ensinar outra pessoa. Cada etapa reaproveita o texto da
anterior. Pare na etapa que já resolve o seu problema.

A ideia de pedir explicações em ASD-STE100 foi divulgada por Andrej Karpathy. O processo em
etapas segue o guia de Luca Amann: <https://amanndev.com/asd-ste100>. O texto abaixo é próprio;
o do guia tem direitos reservados e não é copiado aqui.

> Em português é uma adaptação: a norma e o dicionário ASD-STE100 existem só em inglês. A IA
> também pode errar em frases curtas e claras. Confira os fatos.

## 1. Pedir a explicação em texto

Cole em qualquer assistente, trocando o assunto:

```text
Explique [ASSUNTO] em português, no espírito do ASD-STE100.
Use frases de até 20 palavras, em voz ativa, com uma ideia cada.
Use sempre o mesmo termo para a mesma coisa.
Comece direto pela explicação e termine quando ela terminar.
Defina no fim os três termos técnicos principais, uma frase para cada um.
```

Versão leve, para o dia a dia ("80% ASD"):

```text
Explique [ASSUNTO] com frases curtas e voz ativa, quase no padrão ASD-STE100.
O tom pode ser natural. Use no máximo uma analogia.
```

Confira: alguma frase longa? dois nomes para a mesma coisa? introdução ou conclusão sobrando?

## 2. Deixar o modo fixo

- **Nesta base:** a skill já está instalada. Diga "explica em ASD" ou use `/asd-ste100`.
- **Num projeto seu:** inclua no `AGENTS.md` ou `CLAUDE.md`:
  `Quando eu pedir explicação, use a skill asd-ste100 no modo em português.`
- **No claude.ai ou outro chat:** cole o pedido da etapa 1 nas instruções do projeto.

## 3. Diagrama

Peça o resultado em Mermaid, que o GitHub desenha sozinho. Use no máximo 8 caixas, rótulos de
até 4 palavras e uma frase de resumo por caixa, abaixo do diagrama.

```mermaid
flowchart LR
  A[Roteiro] --> B[Conferir frases]
  B --> C[Narrar]
  C --> D[Animar]
  D --> E[Vídeo]
```

## 4. Página interativa

Quando o leitor aprende mexendo, peça:

```text
Crie uma página HTML única, sem bibliotecas nem endereços externos, que explique [ASSUNTO].
Inclua um controle que o leitor possa mover e mostre o efeito na hora.
Escreva os textos em ASD. Todo controle tem rótulo e funciona pelo teclado.
```

Abra o arquivo no navegador e teste. Para revisar a tela, use `/impeccable audit`.

## 5. Vídeo explicativo

`scripts/video_asd.py` confere o roteiro, narra cada cena com o
[Piper](https://github.com/OHF-Voice/piper1-gpl) e anima com o
[Manim Community](https://www.manim.community/). Não precisa de `ffmpeg` nem de serviço pago.

**Antes da primeira vez.** O Manim compila duas bibliotecas, então a máquina precisa de um
compilador C e dos cabeçalhos do Cairo e do Pango:

```bash
# Ubuntu/Debian (pede sudo: confira o comando antes)
sudo apt install build-essential pkg-config libcairo2-dev libpango1.0-dev
# macOS
brew install cairo pango pkg-config
```

No Windows pode ser necessário o Microsoft C++ Build Tools. Não testado no Windows nem no macOS.

**Usar.** Copie `scripts/roteiro-exemplo.toml`, escreva as cenas e rode:

```bash
uv run scripts/video_asd.py meu-roteiro.toml meu-video.mp4 --conferir   # só confere as frases
uv run scripts/video_asd.py meu-roteiro.toml meu-video.mp4              # gera o vídeo
```

Na primeira execução o `uv` baixa o Python 3.12 e os pacotes, e o script baixa a voz
`pt_BR-faber-medium` (cerca de 60 MB) para `~/.cache/piper-voices`.

## Licenças

| Item | Licença |
|------|---------|
| Manim Community | MIT |
| Piper (programa de voz) | GPL-3.0 |
| Voz `pt_BR-faber-medium` | conjunto de dados CC0, segundo a ficha do modelo |
| Mermaid | MIT |

O guia de origem também cita a ElevenLabs, que é serviço pago e proprietário: esta base não a
usa. Outra opção livre de narração é o VoiceStudio (AGPL-3.0). A norma ASD-STE100 é da ASD:
gratuita a pedido em <https://www.asd-ste100.org>, mas não pode ser redistribuída.
