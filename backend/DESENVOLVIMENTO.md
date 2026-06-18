# DESENVOLVIMENTO.md

# Controle Financeiro

**Projeto Horizonte**

---

# Objetivo

Desenvolver um software real de Controle Financeiro como projeto de portfólio.

O projeto possui dois objetivos simultâneos:

1. Construir um produto utilizável.
2. Aprender tecnologias durante o desenvolvimento, priorizando conceitos em vez de ferramentas.

Todo o desenvolvimento é incremental. Cada funcionalidade deve surgir para resolver uma necessidade real do sistema.

---

# Filosofia de Desenvolvimento

Princípios definidos para este projeto:

* Construção incremental.
* Explicação durante o desenvolvimento.
* Funcionalidade antes de complexidade.
* Arquitetura suficiente para crescer.
* Conceitos acima de ferramentas.
* Backend antes do Frontend.
* Discussões arquiteturais sempre baseadas em argumentos técnicos.
* Decisões encerradas após consenso, evitando rediscussões desnecessárias.

---

# Objetivo do Produto

O Controle Financeiro nasceu da seguinte necessidade:

O usuário conhece sua receita mensal.

Possui despesas recorrentes.

Realiza gastos avulsos diariamente.

Deseja visualizar sua situação financeira real.

Deseja acompanhar objetivos financeiros.

Pretende futuramente importar extratos bancários para automatizar o controle.

---

# Arquitetura Inicial

Estrutura definida:

```
controle-financeiro/

backend/

frontend/

DESENVOLVIMENTO.md
```

Decisão:

Backend e Frontend serão projetos independentes.

A comunicação ocorrerá através de API REST.

---

# Stack Tecnológica

Backend

* Python
* FastAPI

Frontend

* HTML
* CSS
* JavaScript

(futuramente)

Persistência

* JSON (primeira etapa)
* SQLite
* PostgreSQL

Controle de versão

* Git (quando o backend atingir um estado funcional consistente)

---

# Estrutura Atual do Backend

Estrutura criada até o momento:

```
backend/

.venv/

models/

services/

main.py

requirements.txt
```

---

# Modelos Implementados

## Movimentação

Representa qualquer entrada ou saída financeira.

Campos atuais:

* descrição
* valor
* tipo
* categoria

---

## Categoria

Representa uma categoria cadastrável pelo usuário.

Campo:

* nome

---

# Serviços Implementados

## movimentacao_service

Responsável por:

* adicionar movimentações
* listar movimentações
* calcular resumo financeiro

---

## categoria_service

Responsável por:

* cadastrar categorias
* listar categorias
* localizar categorias existentes

---

# API Implementada

## Movimentações

POST /movimentacoes

GET /movimentacoes

---

## Categorias

POST /categorias

GET /categorias

---

## Resumo Financeiro

GET /resumo

Retorna:

* total de entradas
* total de saídas
* saldo

---

# Regras de Negócio Implementadas

## Validação de Categoria

Uma movimentação somente pode ser cadastrada caso a categoria exista.

Caso contrário:

HTTP 400

Mensagem indicando qual categoria não foi encontrada.

Objetivo:

Garantir integridade dos dados.

---

# Decisões Arquiteturais

## API antes do Frontend

Decidido que todo o sistema será construído inicialmente através da API.

O Frontend consumirá essa API posteriormente.

Motivação:

Separação de responsabilidades.

Facilidade para evolução futura.

Possibilidade de múltiplos clientes (Web, Mobile, Desktop).

---

## Categoria independente

Categorias possuem cadastro próprio.

Movimentações apenas utilizam categorias existentes.

---

## Nome das funções

Padronização adotada:

* adicionar_movimentacao()
* listar_movimentacoes()

A nomenclatura foi escolhida por refletir melhor a responsabilidade das funções.

---

## Recorrência

Discussão realizada durante a modelagem.

Conclusão registrada:

**Recorrência não significa valor fixo.**

Uma conta recorrente representa um compromisso periódico.

Seu valor poderá variar em cada ocorrência.

Exemplo:

Condomínio.

É recorrente.

Não necessariamente possui o mesmo valor todos os meses.

Essa decisão deverá orientar futuras implementações.

---

# Roadmap Atual

## Fase 1

Backend

✔ Estrutura do projeto

✔ FastAPI

✔ Movimentações

✔ Categorias

✔ Resumo Financeiro

✔ Validação entre movimentações e categorias

⬜ Persistência dos dados

⬜ Contas recorrentes

⬜ Objetivos financeiros

⬜ Importação de extratos

---

## Fase 2

Frontend

Interface Web.

Integração completa com a API.

---

## Evoluções Futuras

A definir conforme necessidade do produto.

Exemplos já considerados:

* autenticação
* deploy
* Docker
* PostgreSQL
* testes automatizados

A implementação dependerá da evolução natural do projeto.

---

# Próximas Implementações Confirmadas

1.

Persistência em JSON.

Objetivo:

Manter dados após reinicialização do servidor.

---

2.

Criação da camada de persistência.

Objetivo:

Separar regras de negócio da forma como os dados são armazenados.

Essa separação permitirá migrar posteriormente para SQLite e PostgreSQL sem alterar a interface dos serviços.

---

3.

Rotas exclusivas de desenvolvimento.

Exemplo:

DELETE /dev/limpar-dados

Objetivo:

Permitir reiniciar rapidamente o ambiente de testes.

Essas rotas existirão apenas durante o desenvolvimento.

---

# Lições Aprendidas

Até o momento foram consolidados os seguintes conceitos:

* organização em camadas
* modelos
* serviços
* API REST
* validação de dados
* regras de negócio
* arquitetura incremental
* separação entre interface e persistência

---

# Uso de Inteligência Artificial

Durante o desenvolvimento a IA foi utilizada como ferramenta de engenharia de software para:

* discussão arquitetural;
* revisão de modelagem;
* auxílio em debugging;
* explicação de tecnologias;
* documentação técnica;
* planejamento incremental;
* revisão de decisões.

Todas as decisões finais foram analisadas durante o desenvolvimento do projeto e implementadas de forma consciente.

---

# Log de Desenvolvimento

## 2026-06-16

Início oficial do desenvolvimento do Controle Financeiro.

### Implementado

* estrutura inicial do projeto;
* ambiente virtual Python;
* FastAPI;
* modelos iniciais;
* serviços;
* cadastro de movimentações;
* listagem de movimentações;
* resumo financeiro;
* cadastro de categorias;
* validação entre categorias e movimentações.

### Principais decisões

* Backend desenvolvido antes do Frontend.
* API REST como núcleo da aplicação.
* Categorias independentes.
* Documentação técnica permanente.
* Construção incremental.
* Persistência será implementada em etapas (JSON → SQLite → PostgreSQL).
* Contas recorrentes representarão compromissos financeiros e não valores fixos.

### Situação do Projeto

Backend funcional em desenvolvimento.

Próximo ciclo:

Implementação da camada de persistência e da primeira estratégia de armazenamento permanente.

# Atualização de Desenvolvimento

## Sprint: Persistência em JSON

### Objetivo

Implementar a primeira camada de persistência do sistema, permitindo que os dados permaneçam armazenados após o encerramento da aplicação.

### Implementações

* criação da camada `persistencia`;
* implementação do `json_repository`;
* criação das funções:

  * `garantir_arquivo()`;
  * `ler_json()`;
  * `escrever_json()`;
  * `limpar_json()`;
* criação do arquivo `config.py`;
* centralização dos caminhos dos arquivos de dados;
* migração dos serviços para utilizar persistência em JSON;
* criação da rota de desenvolvimento:

```
DELETE /dev/limpar-dados
```

### Aprendizados

Durante a implementação foram identificados diversos erros de integração decorrentes da migração da persistência em memória para persistência em JSON.

Esses erros foram corrigidos individualmente através da análise de logs, leitura de tracebacks e testes incrementais.

A etapa consolidou conceitos importantes de depuração (debugging), leitura de exceções e validação do fluxo completo entre API, serviços e camada de persistência.

### Decisão de Desenvolvimento

Ao término de cada Sprint será realizada uma Revisão Geral do Código.

Essa revisão possui os seguintes objetivos:

* verificar consistência da arquitetura;
* identificar pequenas inconsistências de nomenclatura;
* localizar possíveis bugs remanescentes;
* manter a padronização do projeto sem interromper constantemente o desenvolvimento.

Essa revisão não deverá alterar decisões arquiteturais já consolidadas, salvo quando houver necessidade técnica comprovada.

### Pendências identificadas durante a validação

Durante os testes de persistência foi identificado que objetos do tipo `date` não são serializáveis diretamente pelo módulo `json` da biblioteca padrão do Python.

Foi decidido adotar o padrão ISO 8601 para armazenamento de datas, garantindo compatibilidade futura com FastAPI, SQLite e PostgreSQL.

Também foi identificado que uma falha durante a escrita pode corromper o arquivo JSON, tornando necessária uma estratégia de escrita mais segura em uma próxima etapa de estabilização da persistência.

# Encerramento da Sprint 1 | Persistência em JSON

## Objetivo da Sprint

Concluir a primeira versão funcional do backend do Controle Financeiro utilizando persistência em arquivos JSON, estabelecendo uma arquitetura organizada e preparada para futuras migrações de banco de dados.

---

## Funcionalidades implementadas

### Estrutura do projeto

Foi organizada uma arquitetura em camadas contendo:

* models
* services
* persistencia
* dados
* config

Cada diretório passou a possuir responsabilidade única, reduzindo acoplamento entre as partes do sistema.

---

### Persistência

Implementada camada própria de persistência responsável por:

* criação automática dos arquivos JSON;
* leitura de dados;
* escrita de dados;
* limpeza dos arquivos;
* serialização de objetos;
* desserialização dos dados.

Também foi implementada escrita atômica utilizando arquivo temporário seguido de substituição do arquivo original, reduzindo riscos de corrupção durante gravações.

---

### Modelagem

Implementados os modelos:

* Categoria
* Movimentacao

A Movimentacao passou a armazenar referência para Categoria utilizando `categoria_id`, substituindo a referência direta por nome.

Essa alteração prepara o projeto para futuras evoluções sem depender de nomes únicos.

---

### Serviços

Implementadas regras de negócio para:

* cadastro de categorias;
* listagem de categorias;
* busca de categoria por ID;
* cadastro de movimentações;
* listagem de movimentações;
* cálculo do resumo financeiro.

As regras de validação passaram a impedir movimentações utilizando categorias inexistentes.

---

### API

Foram disponibilizadas as rotas:

* categorias
* movimentacoes
* resumo
* limpeza do ambiente de testes

Todas foram validadas utilizando Swagger.

---

## Validação

Foi executado manualmente todo o fluxo da aplicação:

* limpeza dos dados;
* cadastro de categoria;
* consulta das categorias;
* cadastro de movimentação;
* consulta das movimentações;
* cálculo do resumo financeiro;
* tentativa de cadastro utilizando categoria inexistente.

Todos os testes foram concluídos com sucesso.

---

## Revisão Técnica

Foi realizada revisão completa do backend.

Durante a revisão foram identificados pequenos refinamentos de nomenclatura, consistência e organização.

Os ajustes necessários foram implementados imediatamente.

As demais observações ficaram registradas para futuras Sprints, sem necessidade de alteração nesta etapa.

A Sprint foi considerada aprovada.

---

## Resultado

Primeira versão funcional do backend concluída.

A arquitetura encontra-se preparada para evolução com SQLite, PostgreSQL, autenticação, testes automatizados e demais funcionalidades previstas no Projeto Horizonte.

---

## Versão

v0.1.0
