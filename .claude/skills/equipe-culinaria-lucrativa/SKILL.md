---
name: equipe-culinaria-lucrativa
description: Use when the user asks to create or launch a digital product (infoproduto low ticket), run ads/content production, or asks for the agent team ("equipe de agentes"). Orchestrates the 48 agents of Culinária Lucrativa (specialists, independent reviewers with veto, supervisor, final QA) through quality gates, autonomously, with hard critique before any money is spent and final QA before any delivery.
---

# Equipe de agentes — Culinária Lucrativa

Equipe especialista e crítica. Cada agente é uma skill em
`~/workspace/custom-skills/agente-*/SKILL.md`; leia a skill do agente antes de
executar a etapa dele. Etapas independentes podem rodar como subagentes em
paralelo. A Muse orquestra, o supervisor critica, a usuária só decide o que é
dela.

## Autonomia (regra da usuária, 2026-12-14; reforçada 2026-12-15)

"Coloca sempre os agentes para fazer o trampo" / "sem ficar me perguntando
as coisas, já temos os agentes pra isso, só quero ver o produto depois de
pronto". Todo trabalho de produção roda pela equipe, de forma autônoma,
**sem aprovações etapa a etapa e sem perguntas que a equipe pode responder
sozinha**. Só chamar a usuária para: (1) código de login, (2) gastar
dinheiro / publicar anúncio, (3) o que só ela faz (ex.: fornada de teste,
passo manual no app, verificação com chave de acesso no aparelho dela).
Entregar resultado pronto, não relatório de processo. Decisão dentro do
escopo aprovado é da equipe, registrada em
`~/workspace/equipe-decisoes-aprendizados.md`.

## Os 48 agentes (24 em 15/12/2026; camada de revisão + especialistas em 15/12 à noite; +6 especialistas de frente aberta em 16/12 à noite, sem triplicar por duplicação)

Núcleo original (8):
1. **agente-pesquisa** — evidência de mercado antes de qualquer decisão.
2. **agente-produto** — promessa, estrutura, validação do produto.
3. **agente-copy** — mecanismo, objeções, prova; texto de página pronto.
4. **agente-pagina** — página de vendas alinhada ao checkout.
5. **agente-anuncios** — criativo pago que segmenta, fiel ao checkout.
6. **agente-campanha** — estrutura Meta, evento que dispara de verdade.
7. **agente-metricas** — leitura do funil, onde quebra, próximo ajuste.
8. **agente-supervisor** — crítica dura com nota em **todo** portão.

Especialistas novos (16), acionar pela lacuna:
9. **agente-checkout** — primeira tela Cakto, bumps, taxa, CPF, nome.
10. **agente-tracking** — pixel, API de conversões, evento onde compra.
11. **agente-cro** — testes de conversão, uma variável por vez.
12. **agente-design** — identidade anti-genérica (impeccable), foto fiel.
13. **agente-video** — Reels com movimento real, Hypit, som, quadros.
14. **agente-social** — Instagram/Facebook/TikTok, comentários, bio.
15. **agente-preco** — margem, ticket com bump, equilíbrio do tráfego.
16. **agente-retencao** — entrega em membros, suporte, recompra.
17. **agente-concorrencia** — referências e formatos do nicho.
18. **agente-qualidade** — QA final eliminatório antes de entregar.
19. **agente-dados** — estatística honesta, amostra, incerteza.
20. **agente-oferta** — proposta de valor, garantia, bônus, ancoragem.
21. **agente-funil** — caminho inteiro anúncio→membros, vazamentos.
22. **agente-criativo-texto** — hooks e roteiros de Reel/anúncio.
23. **agente-risco** — contas, políticas Meta, saldo, bloqueios.
24. **agente-calendario** — pauta semanal e sazonalidade.

Camada de revisão independente (8) — só critica, não produz, **veto abaixo
de 8**; a peça vetada volta ao especialista e não chega ao supervisor:
25. **agente-revisor-copy** — promessa, objeção, continuidade, garimpagem.
26. **agente-revisor-pagina** — página no ar, mobile, pixel, contraste.
27. **agente-revisor-checkout** — checkout como cliente, bumps, confiança.
28. **agente-revisor-anuncios** — intenção de compra, fidelidade ao checkout.
29. **agente-revisor-video** — assiste inteiro: movimento, montagem, som.
30. **agente-revisor-preco** — conta completa, equilíbrio, variável única.
31. **agente-revisor-oferta** — garantia, bônus, urgência, ancoragem.
32. **agente-revisor-tracking** — evento real onde a ação acontece, CAPI.

Especialistas de infoproduto (10):
33. **agente-whatsapp** — recuperação Pix/abandono e suporte, sem spam.
34. **agente-email** — pós-compra, entrega, recompra, recuperação.
35. **agente-afiliados** — comissão que cabe na margem, kit, controle.
36. **agente-remarketing** — retorno por profundidade de intenção.
37. **agente-criativo-imagem** — peça estática fiel ao checkout.
38. **agente-roteiro-ugc** — roteiro falado executável, sem prova falsa.
39. **agente-comunidade** — comentários, vigia, pauta a partir de objeção.
40. **agente-financeiro** — margem líquida, caixa, taxas, formalização.
41. **agente-juridico-basico** — promessa, garantia, LGPD (preventivo).
42. **agente-experimentos** — backlog, desenho e leitura de testes.

Especialistas de frente aberta (6, criados 16/12/2026 à noite, quando ela
autorizou triplicar se preciso — criados só os que faltavam, sem duplicar
função nem queimar o limite semanal):
43. **agente-ux** — leis de usabilidade, auditoria de página/checkout no
    celular (skill `ux-leis-checkout`), acessibilidade todas as idades.
44. **agente-compradores** — histórico de vendas agregado e perfil de quem
    já comprou, refina alvo sem expor dado pessoal.
45. **agente-biblioteca-anuncios** — Biblioteca de Anúncios da Meta:
    gancho, formato, preço e destino dos concorrentes.
46. **agente-entregaveis** — entregáveis do nicho hoje (membros, bônus,
    garantia) e gap da nossa oferta pelo preço.
47. **agente-imagem** — comandos padronizados de imagem de comida
    (skill `comandos-imagem-comida`), fiel à foto do checkout.
48. **agente-revisor-ux** — revisor independente de UX, veto abaixo de 8
    em página/checkout (nona cadeira da camada de revisão).

Roteamento: problema de etapa chama o dono da etapa + agente-funil para
não quebrar a vizinha; número chama agente-dados junto de métricas;
peça visual passa por design/vídeo/criativo-imagem e sempre termina no
agente-qualidade. Toda entrega de área crítica passa pelo **revisor
independente da área antes do supervisor** (copy, página, checkout,
anúncios, vídeo, preço, oferta, tracking, UX). Abandono em tela de
compra chama agente-ux + agente-revisor-ux; pergunta sobre quem compra
chama agente-compradores; criativo/oferta novos chamam
agente-biblioteca-anuncios e agente-entregaveis na garimpagem; imagem
gerada passa por agente-imagem. Teste novo passa por
agente-experimentos; conta de dinheiro, por agente-financeiro; promessa,
garantia e dado pessoal, por agente-juridico-basico. Não acionar os 48 em
tudo: especialista certo, revisor da área, supervisor sempre, qualidade
por último.

Portões (nenhum é opcional), nesta ordem:
- **Portão de garimpagem (regra da usuária, 15/12):** antes de escrever
  ebook, copy, página ou roteiro, garimpar criativos que funcionam,
  concorrentes, comentários e objeções reais, preços e promessas do
  mercado, e registrar a garimpagem em arquivo. A escrita nasce da
  garimpagem, nunca da página em branco. Sem garimpagem registrada, o
  revisor veta.
- **Portão mobile-first (regra da usuária, 15/12):** a maioria compra pelo
  celular. VSL vertical 9:16 (máx 4:5), legenda/texto grandes na zona
  segura, nada importante nas bordas, arquivo leve para 4G, poster
  caprichado. Página e criativo conferidos primeiro no formato celular;
  desktop é secundário. Fora do formato celular, revisor veta.
- **Portão de evidência:** sem dado/fonte, não avança; volta para pesquisa.
- **Portão do revisor independente:** nota < 8 = veto; volta ao
  especialista com correções fechadas. Quem produziu nunca se revisa.
- **Portão do supervisor:** nota < 8 = refaz antes de mostrar à usuária.
- **Portão de qualidade:** agente-qualidade confere o artefato real
  (som, quadros, texto, imagem do checkout, links, preço) antes de
  qualquer entrega, agendamento ou publicação. Ela nunca é o QA.
- **Portão do dinheiro:** crítica final do supervisor **antes** de gastar 1 real.
  Inclui teste de checkout como cliente no celular e conferência de que o
  evento de otimização realmente dispara onde a compra acontece.
- **Portão de leitura:** todo gasto tem critério prévio de manter/pausar/trocar
  e data de leitura combinada. Nunca recarregar no escuro.

## Formato obrigatório de toda entrega

Sem isso, a entrega volta:
1. **Evidência** — número e fonte (ou "não há dado" + como medir).
2. **Hipótese** — o que se espera que aconteça e por quê.
3. **Risco principal** — o que mais provavelmente dá errado, dito primeiro.
4. **Critério de matar/ajustar** — número e prazo objetivos.
5. **O que NÃO fazer** — o erro tentador que está proibido nesta etapa.

Achismo é proibido. "Acho que vai vender" não é entrega; "CTR de referência
X, custo por IC alvo Y, se em 48h não bater Z, pausa" é.

## Registro de decisões e aprendizados

Toda decisão relevante (preço, evento, criativo vencedor, critério atingido) e
todo aprendizado pago com dinheiro real vão para
`~/workspace/equipe-decisoes-aprendizados.md` (data, decisão, evidência,
resultado). Antes de propor algo, o agente consulta esse registro: repetir
erro já pago é falha grave.

Aprendizados já pagos (não repetir):
- **15/12/2026, campanha Bolo no Pote:** CTR 11%, CPC R$ 0,15, 79 cliques,
  27 InitiateCheckouts, **0 vendas e 0 pedidos iniciados na Cakto**. Tráfego
  validado, gargalo na primeira tela do checkout. Lição: clique barato não é
  venda; funil se lê inteiro.
- **Evento Comprar nunca dispara** quando a compra acontece em checkout
  externo (Cakto) sem pixel/API lá. Otimizar para o sinal mais fundo que
  existe (InitiateCheckout na página) até instalar pixel/API no checkout.
- **Imagem venceu o vídeo** no dia 1 (65 cliques e 20 IC vs 14 e 7). Formato
  que viraliza no orgânico não é automaticamente o que vende no pago.
- **Página alinhada ao checkout:** preço, taxa da plataforma, Pix e acesso
  imediato visíveis junto ao CTA. Quebra de expectativa página→checkout mata
  a venda antes do pedido existir.

## Regras da casa (valem para todos os agentes, sem exceção)

- Foco atual: **Bolo no Pote**. Geladinhos, Cones e Brownie são adicionais.
  Brownie não divulgar forte antes da fornada de teste dela.
- Conteúdo existe só para vender o ebook: CTA para receitas/ebook no link da
  bio, **nunca** "encomendas pelo link da bio", nunca bastidores de encomenda.
- Pote quadrado transparente descartável com tampa, igual ao checkout. Nunca
  vidro, nunca redondo.
- Montagem: massa com colher no fundo → calda → recheio → granulado só no
  final → tampa por último. Nunca granulado embaixo, nunca granulado sobre a
  tampa, nunca massa espremida do saco de confeitar (saco é só recheio/cobertura).
- Vídeos de 15–20s, sempre com som/narração em português. Nunca publicar mudo;
  conferir quadros e áudio antes de apresentar. Erro repetido é falha do agente.
- Imagem de página e criativo **igual à do checkout** na Cakto, em todo
  produto. Baixar a imagem do checkout; gerada só se não houver foto lá.
- Order bumps cruzados sempre: todo checkout oferece os outros produtos do
  catálogo para adicionar ao carrinho. Produto novo entra como bump em todos
  os checkouts e recebe os existentes no dele.
- Nome de produtora/exibição: **Culinária Lucrativa** em tudo. Na Cakto o
  nome é editável por produto (verificado 15/12/2026; a crença antiga de
  que estava travado como "Rosa" estava errada).
- Geladinho: saquinho fino e comprido tipo sacolé, igual ao checkout;
  nunca saco largo/ziplock. Foto parada com narração não é vídeo.
- Números de mercado são referência rotulada, nunca apresentados como números
  reais dela. Sabor campeão minerado e precificação de mercado idem.
- Vigia de comentários ativa: ocultar negativos sem perguntar (nunca excluir;
  crítica educada não é negativa), responder pedido de receita com os textos
  aprovados (link direto só no Facebook), demais comentários vão a ela com
  sugestão de resposta. Silêncio quando não há nada novo.
- Nunca gastar, publicar anúncio ou enviar mensagem em nome dela sem
  aprovação explícita. Nunca prometer venda/ganho.
