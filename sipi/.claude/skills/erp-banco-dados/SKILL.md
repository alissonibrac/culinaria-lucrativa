---
name: erp-banco-dados
description: Modelagem de banco para ERP: tabelas, chaves, índices, migrações e integridade
---

# erp-banco-dados

Dinheiro sempre decimal/inteiro em centavos, nunca float. Datas com fuso, criado_em/atualizado_em e usuário responsável em tabelas críticas. Exclusão lógica (ativo/excluido_em) em cadastros; documento fiscal/financeiro nunca é apagado, é cancelado/estornado. Chaves estrangeiras reais, unicidade por empresa (ex.: SKU único por empresa), índices nas consultas de listagem e relatório. Migrações versionadas, reversíveis quando possível, testadas com cópia de dados reais. Backup automático e restauração testada, não só configurada.
