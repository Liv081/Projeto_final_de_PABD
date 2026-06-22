
# Projeto Final - Sistema de Lanchonete

Este projeto reúne os dois sistemas enviados em um único projeto organizado.

## Estrutura

- src/backend
  Sistema principal da lanchonete com:
  - models
  - repositories
  - services
  - db
  - sql

- src/crud_complementar
  CRUD complementar contendo:
  - domínio
  - dados
  - apresentação
  - negócio

- banco_de_dados
  Scripts SQL do projeto

## Como executar

1. Instale as dependências:

pip install -r src/backend/requirements.txt

2. Execute o sistema principal:

python src/backend/app.py

3. Para executar o CRUD complementar:

python src/crud_complementar/main.py

## Observações

- Nenhum arquivo foi removido.
- Os dois projetos agora fazem parte do mesmo sistema.
- Estrutura organizada para entrega acadêmica.
