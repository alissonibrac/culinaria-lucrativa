---
name: erp-seguranca
description: Segurança de ERP: acesso, dados pessoais, backup e LGPD
---

# erp-seguranca

Validar toda entrada no backend; consulta parametrizada sempre. Dados pessoais mínimos, finalidade clara, exportação/exclusão quando a LGPD pedir. Segredos fora do código (variáveis de ambiente), certificado digital guardado com acesso restrito. Backup automático fora do servidor principal, restauração testada periodicamente. Log de acesso e de erro sem expor senha/documento completo. Atualizar dependências com rotina, não só quando quebra.
