# Glossário do Projeto Horizonte

Este documento registra os termos adotados durante o desenvolvimento.

Seu objetivo é manter consistência entre código, documentação e futuras implementações.

As definições aqui registradas somente serão alteradas quando houver necessidade técnica comprovada.

---

# Classes

Representam modelos do domínio.

Escritas em PascalCase.

Exemplos:

* Categoria
* Movimentacao

---

# Objetos

Representam instâncias dos modelos.

Escritos em letras minúsculas.

Exemplos:

* categoria
* movimentacao

---

# Coleções

Representam listas de objetos.

Sempre escritas no plural.

Exemplos:

* categorias
* movimentacoes

---

# Serviços

Representam ações executadas sobre o domínio.

Sempre iniciados por verbos.

Exemplos:

* adicionar_categoria()
* buscar_categoria()
* listar_categorias()
* adicionar_movimentacao()
* listar_movimentacoes()
* calcular_resumo()

---

# Persistência

Responsável exclusivamente pelo armazenamento e recuperação de dados.

Funções atuais:

* garantir_arquivo()
* ler_json()
* escrever_json()
* limpar_json()

---

# Configuração

Centraliza informações utilizadas por todo o projeto.

Exemplos:

* CAMINHO_CATEGORIAS
* CAMINHO_MOVIMENTACOES

---

# Estrutura

* models
* services
* persistencia
* dados

Cada diretório possui uma responsabilidade específica.

---

# Princípio Geral

A consistência do projeto possui prioridade sobre preferências individuais de escrita.

Após uma decisão de nomenclatura ser consolidada, ela somente deverá ser alterada quando existir uma justificativa técnica clara.

O objetivo é reduzir retrabalho, facilitar manutenção e tornar o desenvolvimento progressivamente mais previsível.
