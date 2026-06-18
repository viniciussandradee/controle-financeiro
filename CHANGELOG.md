# CHANGELOG

Todas as mudanças relevantes do Projeto Horizonte serão registradas neste documento.

O projeto segue Versionamento Semântico (Semantic Versioning).

---

# v0.1.0

## Adicionado

* Primeira versão funcional do backend.
* Persistência utilizando arquivos JSON.
* Cadastro de categorias.
* Cadastro de movimentações.
* Cálculo de resumo financeiro.
* Estrutura em camadas (models, services, persistencia e config).
* Escrita atômica dos arquivos JSON.
* Serialização de datas em ISO 8601.

## Alterado

* As movimentações passaram a referenciar categorias através de `categoria_id`.

## Corrigido

* Consistência entre serialização e desserialização de datas.
* Ajustes de nomenclatura durante a revisão técnica da Sprint.

---

Versão publicada ao término da Sprint 1.
