---
name: erp-arquitetura
description: Arquitetura de ERP: módulos, camadas, multi-empresa, eventos e decisões técnicas
---

# erp-arquitetura

Módulos por domínio (cadastros, vendas, compras, estoque, financeiro, fiscal, produção, RH) com fronteiras claras; regra de negócio no backend, nunca só na tela. Multi-empresa/filial desde o início: toda tabela de negócio carrega empresa_id e toda consulta filtra por ela. Transações atômicas para operações que mexem em vários módulos (venda baixa estoque + gera contas a receber + movimenta caixa). Eventos de domínio para efeitos colaterais auditáveis. Decisões registradas em ADR curto: contexto, decisão, consequência. Nada de reescrever módulo funcionando sem teste que prove o comportamento atual.
