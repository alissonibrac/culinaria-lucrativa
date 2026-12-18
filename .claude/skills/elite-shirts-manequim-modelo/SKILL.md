---
name: elite-shirts-manequim-modelo
description: Gerar manequim fantasma e foto de modelo IA das camisetas Elite Shirts a partir da foto real, mantendo cor, logo e estampa fiéis, com conferência antes de publicar. Use para completar os campos ghost e modelo das variantes do site elite-shirts.vercel.app.
---

# Elite Shirts — manequim fantasma e modelo IA

## Verdade sobre a ferramenta

Skill é instrução, não gera imagem sozinha. Para gerar é preciso uma
ferramenta/modelo de imagem ligado ao agente, nesta ordem de preferência:

1. **Gemini (Nano Banana) via API** — edita a foto real, melhor fidelidade
   de logo/estampa. Chave gratuita no Google AI Studio, guardada SÓ em
   variável de ambiente `GEMINI_API_KEY` (nunca no chat, nunca no repo).
   Script pronto: `scripts/gerar.py` nesta skill.
2. **Canva** (conector/MCP), se o domínio estiver liberado no ambiente.
3. **Pollinations.ai** — grátis e sem chave, mas é texto→imagem: NÃO edita
   a foto real, então inventa logo/estampa. Não usar para produto com marca.

Sem nenhuma dessas, o agente não gera: ele prepara prompt, fila e QA, e a
geração fica com quem tem a ferramenta (ex.: Muse).

## Entrada obrigatória

Foto real da camiseta (pasta CAMISETAS do Drive ou `img/` do site).
Nunca gerar sem referência: logo de marca inventado é defeito eliminatório.

## Prompt mestre — manequim fantasma (ghost)

> Transform this exact t-shirt photo into a ghost mannequin product shot:
> the same shirt floating in the shape of an invisible torso, front view,
> clean light studio background, soft shadow below. Keep the exact same
> color, fabric texture, collar, tag, logo and print — do not redraw,
> move, resize or "improve" the logo/print. Remove hanger, table, props
> and background. Vertical 3:4 composition, shirt centered, full garment
> visible including sleeves and hem.

## Prompt mestre — modelo IA

> Show a person wearing this exact t-shirt, front view, clean light studio
> background, natural pose, face cropped or neutral. Keep the exact same
> shirt color, collar, logo and print — do not redraw, move, resize or
> "improve" the logo/print. Vertical 3:4 composition. This is an
> illustrative AI model photo.

## Conferência antes de publicar (obrigatória, uma a uma)

- Logo/estampa idênticos à foto real: texto legível, posição e tamanho iguais.
- Cor igual à da foto (comparar lado a lado), gola e etiqueta coerentes.
- Manequim: sem cabide, sem mão, sem corpo, camisa inteira visível.
- Modelo: mãos/rosto sem deformação, camisa sem distorção no peito.
- Reprovou: regenerar uma vez; reprovou de novo, deixar pendente e anotar.
  Nunca publicar logo errado achando que "passa".

## Saída e integração no site

- Manequim: `img/g<hash>.webp` 900x1200 + thumb `img/g<hash>-sm.webp` 480w.
  Atualizar campo `ghost` da variante nos dados embutidos do index.html.
- Modelo IA: `img/m<hash>.webp` 900x1200 + thumb `-sm`. Campo `modelo`.
- Recomprimir acima de 95 KB (limite de upload do conector Vercel).
- Zoom do site já mostra Manequim → Foto original → Modelo IA quando os
  campos estão preenchidos; card alterna Foto/Manequim.
- Lotes pequenos, conferindo cada imagem; registrar progresso e pendências.

## Uso do script (Gemini)

```bash
export GEMINI_API_KEY=...   # só no ambiente, nunca no chat/repo
python3 scripts/gerar.py manequim foto-original.jpg img/gNOVO.webp
python3 scripts/gerar.py modelo   foto-original.jpg img/mNOVO.webp
```

## Comandos (referência: Reel @gabrielalvess.cc, 2026-11-15)

Adaptados dos comandos de roupa do Reel "Comandos secretos ChatGPT | Roupas".
Comando é atalho de prompt: quem gera é a ferramenta de imagem ligada.

- `/ghost-model` — foto da peça vira apresentação profissional em modelo
  (nosso campo `modelo`) ou manequim fantasma (campo `ghost`), a partir da
  foto real, com a conferência de logo/estampa desta skill.
- `/lookbook` — várias peças da coleção numa apresentação única de catálogo
  (grade limpa, fundo claro, nome/preço por peça). Bom para divulgação no
  WhatsApp/Instagram; usar só fotos já conferidas do site.
- `/fashion-campaign` — imagem de campanha lifestyle/editorial com a peça
  vestida, cenário e luz de campanha. Rotular como imagem de IA quando for
  modelo gerado; nunca apresentar como foto real do produto.
- `/product-variants` — todas as cores do mesmo modelo numa imagem só,
  grade alinhada, mesma luz e enquadramento. Conferir cada cor contra a
  foto real correspondente antes de publicar.

## Vídeo POV em manequim (referência: Reel @airon.ia)

Fluxo: foto real da peça → imagem limpa da camiseta em manequim (nosso
`ghost`/`modelo`) → vídeo curto POV a partir dessa imagem.

Prompt de vídeo (do Reel, adaptar por peça):
> Vídeo POV, mãos masculinas passam sobre a peça de roupa e mostram os
> detalhes como gola e tecido, de forma rápida e dinâmica.

Regras: vertical 9:16, movimento real das mãos tocando gola/manga/estampa,
logo/estampa fiéis durante todo o clipe (conferir quadros), som/narração ou
trilha, legenda grande. Um vídeo por produto para TikTok Shop/Instagram/
WhatsApp; nunca apresentar como filmagem real da peça.

## Vídeo runway UGC (referência: Reel @incrediblegraphics.in)

Comando `/runwayugc`: 3-4 peças juntas num vídeo vertical 9:16 estilo
passarela/showcase em estúdio escuro, peças em cabide ou manequim,
close-ups rápidos nos detalhes (logo, estampa, gola), trilha energética,
cortes no ritmo. Prompt base do Reel: "Make a /runwayugc video of these
clothes in an amazing professional style 9:16 without any mistake".
Regras da casa: partir das fotos reais conferidas, logo/estampa fiéis em
todos os quadros, legenda grande com nome/preço/atacado, rotular modelo IA
quando houver pessoa gerada. Bom para lançar coleção/lote novo.

Prompt de imagem POV (referência: Reel @jonathan.barbosa05, feito no Muse):
> Crie uma imagem POV mostrando essa roupa sem ninguém vestindo ela, num
> fundo UGC com mãos ajeitando ela, formato 9:16.
Depois animar em vídeo POV UGC de 10s vertical. Na nossa casa o vídeo sai
COM som/narração e legenda grande (o do Reel saiu sem fala e sem música).
