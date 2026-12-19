---
name: assistir-video-quadros
description: Assistir vídeo de verdade extraindo quadros e olhando as imagens, em vez de só ler a transcrição. Use sempre que precisar avaliar, conferir ou desmontar um vídeo (gerado, de referência ou do usuário) antes de apresentar, agendar ou publicar.
---

# Assistir vídeo pelos quadros

IA que só lê a transcrição perde tudo que passa na tela: produto errado
na mão, texto cortado, selo borrado, embalagem trocada. Vídeo se
confere olhando.

## Passo a passo

1. **Extrair quadros** com ffmpeg, um a cada 2–4 segundos, em tira ou
   arquivos separados:
   `ffmpeg -i video.mp4 -vf "fps=1/3,scale=360:-1,tile=6x1" -frames:v 1 quadros.jpg`
2. **Olhar cada quadro** (abrir a imagem e ler de verdade): produto
   certo e igual à referência em todos os quadros, texto/legenda sem
   corte nem erro, nada borrado ou coberto, movimento real entre
   quadros (foto parada com narração não é vídeo).
3. **Conferir o áudio na faixa**, não no roteiro: duração, presença de
   som e fala completa sem corte no fim.
   `ffprobe -show_entries format=duration -of csv=p=0 video.mp4`
4. **Reportar a conferência** junto da entrega: o que foi olhado, o que
   passou e qualquer defeito, antes de apresentar ou agendar.

## Regras da casa que esta conferência protege

- Produto na mão igual à foto do checkout em todos os quadros.
- Apresentadora UGC fala só do produto desde o primeiro segundo, sem
  se apresentar.
- Som/narração sempre, legenda grande e legível, movimento real.
- Defeito achado = refazer ou avisar, nunca apresentar como pronto.
