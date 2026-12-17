# SIPI — ERP em construção

Programa ERP chamado **SIPI**, desenvolvido com Claude Code. Este pacote traz
as skills para melhorar o projeto: copie a pasta `.claude/` para a raiz do
projeto SIPI e abra o Claude Code lá; as skills são reconhecidas sozinhas.

## Skills incluídas

- **ERP (criadas para o SIPI):** `erp-arquitetura`, `erp-banco-dados`,
  `erp-financeiro`, `erp-estoque`, `erp-vendas-pdv`, `erp-fiscal-nfe`,
  `erp-usuarios-permissoes`, `erp-relatorios-bi`, `erp-testes-qa`,
  `erp-seguranca`, `erp-ux-operacional`, `erp-api-integracoes`.
- **Método de trabalho:** Superpowers (brainstorm, plano em tarefas pequenas,
  debug sistemático, verificação antes de declarar pronto), `napkin`
  (caderno de erros do projeto).
- **Interface:** `impeccable`, `frontend-design`, `web-design-guidelines`,
  `21st`, `motionsites-web-builder`, `design-md-references`, GSAP
  (`gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`,
  `gsap-performance`).
- **Produto e negócio:** `founder-*` (oferta, preço, marketing, lançamento,
  CFO, board) e `deploy-to-vercel`.

Origem das skills de terceiros: ver `REPOSITORIOS.md` neste pacote.

## Regras de trabalho

- Português brasileiro, direto. Entregar funcionando e testado, sem aprovação
  etapa por etapa; chamar a usuária só para decisão de negócio, gasto e
  acesso/credencial.
- Antes de codar módulo novo: entender o fluxo real de quem vai usar,
  garimpar como ERPs bons resolvem, planejar em tarefas pequenas (Superpowers).
- Dinheiro e estoque nunca são editados à mão: tudo nasce de documento e
  movimentação, com estorno em vez de apagar histórico.
- Toda regra que mexe com dinheiro/estoque/imposto ganha teste automatizado.
- Multi-empresa, permissões por ação e auditoria desde o início, não depois.
- Conferir a tela como usuário: teclado, velocidade, erro claro, celular.
- Registrar erros e decisões no `napkin` para não repetir o mesmo problema.
