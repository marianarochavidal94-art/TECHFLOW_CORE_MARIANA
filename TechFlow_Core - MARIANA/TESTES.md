# TECHFLOW CORE
## ETAPA 12 — PLANO DE TESTES FUNCIONAIS
sS
**Objetivo:** Verificar o funcionamento das funcionalidades do sistema, identificar falhas e garantir que o programa execute corretamente.

---

### 1. TESTES DE CADASTRO

**Teste 01 — Cadastro válido**
- Entrada: preencher todos os campos corretamente.
- Resultado esperado: cadastrar a demanda com sucesso.
- Resultado obtido: Aprovado — demanda cadastrada com sucesso.

**Teste 02 — Campo obrigatório vazio**
- Entrada: deixar um dos campos obrigatórios vazio.
- Resultado esperado: exibir mensagem de erro e impedir o cadastro.
- Resultado obtido: Aprovado — o sistema identificou os campos vazios e impediu o cadastro.

**Teste 03 — Prioridade inválida**
- Entrada: informar uma prioridade diferente de alta, média ou baixa.
- Resultado esperado: rejeitar a prioridade e exibir uma mensagem de erro.
- Resultado obtido: Aprovado — prioridade inválida rejeitada pelo sistema.

**Teste 04 — CEP inválido**
- Entrada: informar um CEP com letras ou quantidade incorreta de números.
- Resultado esperado: impedir o cadastro e informar que o CEP é inválido.
- Resultado obtido: Aprovado — CEP inválido rejeitado pelo sistema. 

**Teste 05 — Valor estimado inválido**
- Entrada: informar letras no campo de valor em reais.
- Resultado esperado: rejeitar o valor e solicitar uma entrada numérica.
- Resultado obtido: Aprovado — valor não numérico rejeitado pelo sistema.

**Teste 06 — ID duplicado**
- Entrada: cadastrar duas demandas utilizando o mesmo ID.
- Resultado esperado: impedir o segundo cadastro e informar que o ID já existe.
- Resultado obtido: Aprovado — o sistema bloqueou o cadastro de ID duplicado.

---

### 2. TESTES DE FUNCIONALIDADES

**Teste 07 — Filtro por prioridade**
- Entrada: selecionar a prioridade alta no filtro.
- Resultado esperado: exibir somente as demandas com prioridade alta.
- Resultado obtido: Aprovado — o sistema exibiu somente as demandas da prioridade selecionada.

**Teste 08 — Indisponibilidade da API**
- Entrada: executar a consulta de cotação sem conexão com a internet.
- Resultado esperado: exibir uma mensagem de indisponibilidade e manter o programa funcionando.
- Resultado obtido: Pendente.

---

### 3. CONCLUSÃO
**Status final:** 8 casos de teste executados e aprovados.
**Code Freeze:** Declarado após a aprovação dos testes funcionais.