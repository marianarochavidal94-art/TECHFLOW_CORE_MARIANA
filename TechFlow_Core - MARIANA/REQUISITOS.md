TECHFLOW CORE
 Documento de Engenharia de Requisitos

Projeto: TechFlow Core  
Linguagem: Python  
Interface: Linha de comando (CLI)  
Unidade Curricular: Desenvolvimento de Sistemas I

-1. Requisitos Funcionais (RF)

Os requisitos funcionais representam as funções que o sistema deverá realizar.

RF01 – Cadastrar demanda: O sistema deverá permitir o cadastro de novas demandas, armazenando informações como título, solicitante, prioridade e CEP.

RF02 – Listar demandas: O sistema deverá apresentar todas as demandas cadastradas, permitindo visualizar suas principais informações.

RF03 – Buscar demanda: O sistema deverá permitir localizar uma demanda específica por meio de seu identificador (ID).

RF04 – Atualizar status: O sistema deverá permitir alterar o status de uma demanda conforme seu andamento.

RF05 – Excluir demanda: O sistema deverá permitir excluir uma demanda cadastrada por meio de seu ID.

RF06 – Consultar CEP e cotação:O sistema deverá consultar informações de endereço por meio da API ViaCEP e obter a cotação do dólar por meio da AwesomeAPI.

 2. Requisitos Não Funcionais (RNF)

Os requisitos não funcionais definem as características de qualidade e funcionamento do sistema.

RNF01 – Segurança: O sistema deverá tratar entradas inválidas e erros durante sua execução, evitando interrupções inesperadas.

RNF02 – Integridade: O sistema deverá impedir o cadastro de demandas com campos obrigatórios vazios e IDs duplicados.

RNF03 – Usabilidade: O sistema deverá apresentar menus e mensagens claras para facilitar a utilização pelo usuário.

RNF04 – Desempenho: O sistema deverá executar suas operações de cadastro, consulta, atualização e exclusão de maneira rápida.

RNF05 – Compatibilidade: O sistema deverá funcionar em ambiente Python 3.x, utilizando interface de linha de comando (CLI) e bibliotecas nativas do Python.

3. Objetivo dos Requisitos

Estabelecer as funcionalidades e características necessárias para o desenvolvimento do TechFlow Core, garantindo organização, segurança, integridade e facilidade de utilização no gerenciamento de demandas.