---
name: comandos-imagem-comida
description: Comandos padronizados de geração de imagem para confeitaria (/sabores, /cena-de-venda, /produto-limpo) com as regras visuais da casa. Use ao gerar imagem de criativo, página, carrossel ou ebook de qualquer produto da Culinária Lucrativa.
---

# Comandos de imagem — confeitaria

Origem: Reel do @gabrielalvess.cc (comandos de imagem para roupa,
16/12/2026) traduzido para comida. Objetivo: a equipe gerar sempre no
mesmo padrão, sem reinventar prompt a cada peça. A usuária confirmou o
nível de referência: geladinhos gerados por IA idênticos ao que ela vai
vender — close apetitoso, textura cremosa visível, sem exagero.

## Regras da casa (eliminatórias, valem para todo comando)

- **Foto do checkout é a referência** de geração e de conferência.
  Imagem de página/criativo igual à do checkout, em todos os produtos.
- **Bolo no Pote:** pote quadrado, transparente, plástico descartável,
  com tampa. Nunca vidro, nunca redondo.
- **Geladinho:** saquinho fino e estreito de sacolé (~5×23 cm). Nunca
  saco largo, nunca ziplock.
- Montagem em vídeo/imagem de processo: massa no fundo → calda →
  recheio → granulado sobre o recheio → tampa por último. Massa com
  colher; saco de confeitar só para recheio e cobertura.
- Conferir quadros/resultado contra estas regras antes de apresentar.
  Ela nunca é a revisora: erro básico pego por ela é repetição.

## Os comandos

### /produto-limpo
Produto sozinho, limpo, idêntico ao checkout (equivalente ao
"ghost-model"). Uso: hero de página, imagem de checkout, capa de ebook.
Prompt base: foto de produto, fundo neutro claro, luz suave de janela,
pote quadrado transparente com tampa [ou saquinho fino de sacolé],
textura cremosa visível, sem texto, sem pessoa, sem props que distraiam.

### /sabores
Variantes do mesmo produto, mesmo enquadramento, mesma luz, só muda o
sabor (equivalente a "product-variants"). Uso: carrossel de sabores,
grade de página, criativo de variedade. Gerar a série inteira de uma
vez a partir da mesma referência para manter consistência; conferir se
nenhum sabor mudou o formato da embalagem.

### /cena-de-venda
Produto em cena real de venda (equivalente a "fashion-campaign"): mesa
de feira, caixa de encomendas pronta, mão entregando o pote, geladeira
de produção. Uso: criativo de anúncio, prova de "isso vende", bastidor.
Cena crível de confeiteira caseira brasileira, luz natural, sem luxo
irreal e sem prometer resultado.

## Fluxo

1. Escolher o comando e anexar a foto do checkout como referência.
2. Gerar, conferir contra as regras da casa (embalagem primeiro).
3. agente-criativo-imagem produz; revisor confere embalagem e igualdade
   com o checkout; qualidade dá o ok final antes de mostrar a ela.
4. Guardar o prompt final junto da peça para reuso na série.
