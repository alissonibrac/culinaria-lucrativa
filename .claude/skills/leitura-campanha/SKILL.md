---
name: leitura-campanha
description: Protocolo de leitura de campanha Meta com critério escrito antes, uma variável por vez, gatilhos numéricos, break-even, quando pausar e como reportar zero venda com honestidade. Use em toda leitura de campanha e decisão de gasto.
---

# Leitura de campanha — protocolo

Origem: campanha Bolo no Pote, 15–16/12/2026 — R$ 17,04 + R$ 23,59,
52 InitiateCheckouts, 0 pedidos, 0 vendas. O que protegeu o orçamento
não foi intuição: foi critério escrito antes e uma variável por vez.

## Antes de gastar

- Critério de leitura escrito: métrica, gatilho numérico, ação para
  cada cenário. Sem critério, não publica.
- Break-even calculado: custo por IC ÷ líquido por venda = conversão
  mínima IC→venda. Ex.: IC a R$ 1,02 e líquido Pix ~R$ 17,48 a
  R$ 19,97 → ~5,8%. Cortar preço sobe o break-even (a R$ 13,97, líquido
  ~R$ 11,48 → ~8,9%): preço menor exige conversão maior para empatar.
- Evento de otimização conferido onde ele realmente dispara (compra na
  Cakto sem pixel/CAPI = otimizar InitiateCheckout, nunca Comprar).
- Saldo cobre o dia inteiro do teste; leitura com entrega segurada por
  saldo é amostra suja, declarar isso.

## Durante

- Uma variável por vez. Mexer em preço + página + criativo no mesmo dia
  destrói a leitura: nunca se descobre o que funcionou.
- Gatilhos de referência (ajustar por campanha, escrever antes):
  15+ IC e zero pedidos → variável seguinte; pedido ou venda → manter e
  decidir próximo passo; <10 IC → inconclusivo, rodar mais um dia igual.
- Diagnóstico pela forma do zero: zero pedidos nem iniciados = fricção
  da primeira tela; pedidos iniciados sem pagamento = preço/confiança
  no resumo. A forma do zero escolhe a variável (ver ux-leis-checkout).
- Estatística honesta: 0 em 31 ainda é compatível com conversão de até
  ~8%; 0 em 48, com ~5% a chance de zero já é ~8,5%. Suspeito vira
  gargalo com amostra, não com pressa.
- Anúncio que o Meta parou de entregar (gasto ~zero, 0 IC) é faxina:
  pausar na mesma janela da variável seguinte, não no meio do dia.

## Quando pausar

- Gatilho batido e variável seguinte recusada ou esgotada: pausar é
  decisão legítima dela, apresentar como opção real, sem empurrar gasto.
- Nunca sangrar orçamento diário sem critério de parada combinado.
- Recarga só com decisão dela e saldo real conferido; estimativa de
  saldo rotulada como estimativa.

## Como reportar (inclusive zero venda)

- Honestidade primeiro, sem adoçar: número gasto, número de IC, zero
  pedidos/vendas dito na primeira frase.
- Depois: o que o dinheiro comprou de aprendizado (onde vaza, com
  evidência), hipótese principal, risco principal.
- Fechar com recomendação única e opções de um toque para a decisão
  dela: testar variável X, testar preço, ou pausar. Nenhuma tratada
  como já aprovada.
- Supervisor nota por critério (evidência, hipótese, risco, execução,
  regras da casa); abaixo de 8, refaz antes de mostrar.
- Registrar leitura, decisão e critério no log da equipe
  (~/workspace/equipe-decisoes-aprendizados.md).
