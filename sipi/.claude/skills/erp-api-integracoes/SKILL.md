---
name: erp-api-integracoes
description: APIs e integrações do ERP: e-commerce, marketplaces, bancos, contabilidade
---

# erp-api-integracoes

API versionada, autenticada por token por integração, com limite de uso e log de requisições. Integração idempotente: reenviar o mesmo pedido não duplica venda nem baixa estoque duas vezes. Fila com reprocessamento e tela de erros de integração visível para o usuário, não só log técnico. Mapeamento de produto/cliente entre sistemas guardado e conferível. Exportação contábil no layout do contador, validada com arquivo real antes de prometer.
