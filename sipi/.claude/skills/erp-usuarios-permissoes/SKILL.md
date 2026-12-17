---
name: erp-usuarios-permissoes
description: Usuários, perfis e permissões de ERP com auditoria
---

# erp-usuarios-permissoes

Permissão por ação (ver, criar, editar, excluir, aprovar, exportar) por módulo, agrupada em perfis. Usuário só vê empresas/filiais autorizadas. Ações sensíveis (desconto alto, estorno, ajuste de estoque, fechamento) exigem perfil ou aprovação de segundo usuário. Auditoria: quem fez, quando, valor antes/depois, em financeiro, estoque e cadastros críticos. Senha com hash forte, sessão com expiração, bloqueio após tentativas. Tela esconde o que o perfil não pode, mas o backend sempre valida de novo.
