---
name: ux-leis-checkout
description: As 7 leis de usabilidade (Fitts, Hick, Zeigarnik, Jakob, Goal Gradient, Von Restorff, Miller) aplicadas a página de vendas e checkout no celular, com checklist de auditoria. Use ao diagnosticar vazamento InitiateCheckout→pedido, auditar página/checkout ou propor teste de fricção.
---

# UX — Leis aplicadas a página e checkout

Origem: Reel da @devai.ana (16/12/2026) cruzado com a evidência real da
campanha Bolo no Pote — 52 InitiateCheckouts e 0 pedidos iniciados em dois
dias (15–16/12), com CTR 8,85–11,05% e CPC R$ 0,19–0,21. "Sua tela
funciona e o cliente desiste": o vazamento era esforço na primeira tela do
checkout, não público nem pixel. Esta skill transforma cada lei em
auditoria e teste, sempre mobile-first e acessível para todas as idades.

## As 7 leis no nosso funil

1. **Hick — menos escolhas, decisão mais rápida.** Três order bumps de
   R$ 13,97 antes de pagar é escolha demais na hora errada. Correção:
   bumps só após o primeiro campo preenchido (toggle da Cakto) — teste
   aprovado como primeira variável de fricção. Na página: uma oferta, um
   CTA repetido, nunca três caminhos competindo.
2. **Fitts — botão grande, perto do polegar.** CTA de compra grande,
   contraste alto, alcançável com uma mão; sticky mobile quando a página
   rola. Campo de formulário com alvo de toque generoso; nada de link
   pequeno como ação principal.
3. **Jakob — padrão que a pessoa já conhece.** Checkout esperado pede
   nome/e-mail primeiro; CPF + celular de cara foge do padrão e trava.
   Na Cakto o CPF não é removível: compensar com confiança antes do
   clique (preço total visível na página, garantia, nome do produtor
   "Culinária Lucrativa") para a pessoa chegar decidida.
4. **Von Restorff — um destaque por tela.** Um único elemento em
   destaque por dobra: o preço ou o botão, não os dois gritando. Bumps
   sem competir visualmente com o botão de pagar.
5. **Miller — agrupar em blocos de ~7.** Conteúdo do ebook, bônus e FAQ
   em blocos curtos e escaneáveis; nunca parede de texto. Preço, taxa e
   total agrupados juntos, cedo — preço só no resumo final quebra
   expectativa.
6. **Zeigarnik — tarefa incompleta puxa conclusão.** Mostrar progresso
   ("falta só confirmar") e deixar claro o que já foi feito. Na VSL:
   loop aberto (erro 3 só no ebook) é a versão em copy da mesma lei.
7. **Goal Gradient — perto do fim, acelera.** Perto do pagamento, remover
   distrações: nada de nova oferta entre o formulário e o botão final.
   Upsell é pós-compra (Pudim), nunca antes de pagar.

## Checklist de auditoria (celular, como cliente)

- [ ] Primeira tela do checkout: quantas decisões antes de digitar o
      primeiro dado? Meta: zero.
- [ ] Bumps aparecem só após o primeiro campo? (teste de fricção)
- [ ] Preço total (produto + taxa R$ 0,99) visível antes do checkout,
      igual na página e no resumo?
- [ ] CTA grande, um destaque por dobra, alcançável com o polegar?
- [ ] Nome do produtor, garantia de 7 dias e imagem idênticos à página?
- [ ] Texto grande e legível para pessoa de idade, sem jargão?
- [ ] Nenhuma oferta nova entre formulário e botão de pagar?
- [ ] Popups/timer não cobrem campo nem botão no celular?

## Como usar na equipe

- agente-checkout e agente-cro rodam o checklist antes de propor teste;
  cada item reprovado vira hipótese com a lei citada.
- revisor-checkout usa as leis como critério de veto: violação de Hick
  ou Fitts na primeira tela reprova abaixo de 8.
- Um teste de fricção por vez, critério de 15+ IC ou 24–48h (ver skill
  leitura-campanha). Fricção antes de preço quando zero pedidos nem
  iniciados: preço faria abandonar no meio, fricção trava no começo.
