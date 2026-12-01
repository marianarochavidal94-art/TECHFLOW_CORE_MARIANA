# TECHFLOW CORE
aluna: Mariana R.

## 1. Sobre o projeto
O TechFlow Core é um sistema desenvolvido em Python para gerenciamento de demandas por meio de uma interface CLI (Command Line Interface).
O sistema permite cadastrar, listar, pesquisar, atualizar e excluir demandas, além de filtrar registros por prioridade. Também possui campos para registrar valores estimados em reais e realizar a conversão para dólares por meio de uma API externa.

## 2. Objetivo
Organizar o gerenciamento de demandas, facilitar o acesso às informações e oferecer uma aplicação simples, organizada e funcional.

## 3. Tecnologias utilizadas
- Python 3.13.14
- Interface CLI
- urllib.request
- json
- ViaCEP
- AwesomeAPI
- Visual Studio Code

## 4. Estrutura dos arquivos
- `main.py` — arquivo principal responsável por iniciar o sistema.
- `gerenciador_demandas.py` — contém as funções de cadastro, listagem, pesquisa, atualização, exclusão e filtro.
- `utils.py` — reúne funções utilitárias e validações.
- `integracoes_api.py` — realiza as consultas externas de CEP e cotação do dólar.
- `REQUISITOS.md` — documentação dos requisitos.
- `KANBAN.md` — organização das etapas do projeto.
- `TESTES.md` — documentação dos testes funcionais.
- `COMPROMISSO.md` — registro dos compromissos do projeto.

## 5. Funcionalidades
- Cadastro de demandas.
- Listagem de demandas.
- Pesquisa por ID.
- Atualização de status.
- Exclusão de demandas.
- Filtro por prioridade.
- Registro de valor estimado em reais.
- Conversão de reais para dólares quando a API está disponível.
- Validação de campos obrigatórios e entradas inválidas.

## 6. Segurança e tratamento de erros
O sistema possui validações para impedir campos vazios, prioridades inválidas, CEPs incorretos, valores não numéricos e IDs duplicados.
As consultas externas utilizam tratamento de exceções para evitar que falhas de conexão interrompam a execução do programa.

## 7. Requisitos atendidos
O projeto contempla os requisitos funcionais e não funcionais definidos durante o desenvolvimento, incluindo gerenciamento de demandas, organização modular, validação de dados e tratamento de falhas.

## 8. Como executar
1. Abra a pasta do projeto no Visual Studio Code.
2. Abra o terminal integrado.
3. Execute o comando:
```bash
py main.py
```
4. Utilize as opções apresentadas no menu para acessar as funcionalidades.

## 9. Observação sobre as APIs
A consulta de CEP e a cotação do dólar dependem de conexão com a internet. Durante os testes no laboratório, houve bloqueio de resolução DNS, impedindo a validação das consultas externas nesse ambiente.

## 10. Status do projeto
Projeto desenvolvido como atividade da Unidade Curricular Desenvolvimento de Sistemas I — SENAI.