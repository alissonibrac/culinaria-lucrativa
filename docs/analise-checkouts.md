# Análise dos checkouts — dossiê para o Claude Code (2026-12-18)

A usuária quer que o Claude Code analise os checkouts. Os links abaixo
são públicos: abrem sem login, como o cliente vê. Não precisa entrar
na conta da Cakto (login e senha ficam com a Muse, no cofre dela).
Não conclua compra de teste sem autorização dela.

## Checkouts (9 produtos)
- Bombom de uva verde na travessa, R$ 47,97 (produto chefe): https://pay.cakto.com.br/3787odg_1494050
- Copo da Felicidade que Vende, R$ 27,97: https://pay.cakto.com.br/qhcfi8o_1494006
- Bolo no Pote, R$ 19,97 (preço nunca baixa): https://pay.cakto.com.br/38qffdf_344396
- Açaí na Garrafinha, R$ 17,97: https://pay.cakto.com.br/37wz8ww_1499468
- Geladinhos Gourmet, R$ 13,97: https://pay.cakto.com.br/j8w94ep_330015
- Cones Trufados Gourmet, R$ 13,97: https://pay.cakto.com.br/39kwiza_350719
- Brownie Gourmet que Vende, R$ 13,97: https://pay.cakto.com.br/bk29q7q_1469546
- Pudim Cremoso no Pote, R$ 13,97: https://pay.cakto.com.br/433imrf_1476966
- Sorvete Cremoso no Pote, R$ 13,97: https://pay.cakto.com.br/355smmw_1484569

Páginas de venda: https://culinaria-lucrativa.vercel.app/ (vitrine) e
/<produto>.html de cada um (bombom-uva, copo-felicidade, bolo-no-pote,
acai-garrafinha, geladinhos-gourmet, cones-trufados, brownie-gourmet,
pudim-cremoso, sorvete-cremoso).

## Como está fiado hoje
- Todo checkout oferece os outros produtos como order bump, só depois
  do primeiro campo preenchido. Açaí entra a R$ 9,90, Sorvete a
  R$ 8,90, Geladinhos a R$ 7,90, Brownie a R$ 8,90, Bolo sempre cheio
  a R$ 19,97, Copo cheio a R$ 27,97.
- Bombom: upsell pós-compra Bolo R$ 19,97 cheio, downsell Pudim
  R$ 13,97. Bolo: upsell pós-compra Pudim.
- Garantia de 7 dias e produtora "Culinária Lucrativa" configuradas,
  mas a tela do checkout não exibe as duas.
- Checkouts abrem mostrando parcelamento no cartão (Bombom 3x,
  Copo 3x), embora 90% das vendas históricas sejam no Pix.
- Botão é fixo da Cakto ("Pagar agora"), texto não editável.
- Páginas não avisam taxa por ordem dela: só o preço do produto.
- Pixel Meta 649533029683543 só no navegador; API de Conversões
  desligada, compra no Pix pode não chegar ao Meta.
- Histórico: campanha do Bolo teve 52 inícios de compra e 0 pedidos
  em 2 dias; vazamento na primeira tela do checkout. Em 2025 o mesmo
  checkout vendeu 22 vezes a R$ 19,97, 90,9% Pix.
- Campanha do Bombom: R$ 70/dia, otimização Purchase, liga
  2026-12-19 às 7h com recarga dela.

## O que analisar (critérios da casa)
1. Primeira tela no celular: foto igual à página, preço claro, campo
   inicial sem fricção, para todas as idades, texto grande.
2. Pix em destaque contra parcelamento padrão.
3. Bumps: ordem, preço e texto; ticket máximo por checkout.
4. Confiança: garantia e produtora invisíveis na tela, como compensar
   na página sem avisar taxa.
5. Nota de 0 a 10 por checkout, problema principal primeiro, ajustes
   por impacto. Nada de baixar o Bolo de R$ 19,97.

Registre a análise neste arquivo, abaixo desta linha, e a Muse lê,
confere e executa o que for aprovado na Cakto.

## Dar mão ao Claude Code dentro da conta (MCP oficial da Cakto)
A Cakto tem API e MCP oficiais (docs.cakto.com.br). Com isso o Claude
Code analisa e modifica produtos, ofertas, bumps e config de checkout
de verdade, igual fez nos sites pelo repositório. Quem gera a chave é
a usuária, no painel: Integrações → Cakto API → criar chave "Claude",
leitura e escrita só em produtos, ofertas e order bumps; webhooks não são necessários para ajuste de checkout, permissão mínima. O
client_secret aparece uma vez só e vale como senha: nunca colar em
chat nem commitar no repositório. No terminal do PC dela:
claude mcp add --transport http cakto https://mcp.cakto.com.br -H "X-Cakto-Client-Id: <id>" -H "X-Cakto-Client-Secret: <secret>" -s user
Depois /mcp confere o status. Regras: Bolo nunca abaixo de R$ 19,97,
preço só muda com aprovação dela, nada de apagar produto.
