# ROADMAP

## Sprint Atual

### Persistência em JSON

Status:

🟡 Em validação

Objetivo:

Garantir que todo o fluxo abaixo funcione corretamente:

1. limpar ambiente de testes;
2. cadastrar categoria;
3. listar categorias;
4. cadastrar movimentação;
5. listar movimentações;
6. calcular resumo financeiro.

Após validação completa da Sprint:

* revisar todo o código da persistência;
* revisar nomenclaturas;
* atualizar documentação;
* encerrar oficialmente a Sprint.

---

## Próxima Sprint

Implementação das Contas Recorrentes.

Objetivos iniciais:

* modelagem da recorrência;
* definição das regras de negócio;
* armazenamento das recorrências;
* geração de ocorrências financeiras.

---

## Futuras Sprints

* Objetivos Financeiros;
* Importação de Extratos;
* Persistência em SQLite;
* Persistência em PostgreSQL;
* Testes Automatizados;
* Autenticação;
* Docker;
* Deploy.

### Estabilização da Persistência

- [ ] Serializar datas utilizando ISO 8601.
- [ ] Tornar a escrita dos arquivos JSON resistente a falhas.
- [ ] Validar toda a persistência após reinicialização da aplicação.

# ROADMAP

## Versão Atual

**v0.1.0**

Backend funcional utilizando persistência em JSON.

Sprint concluída.

---

## Próxima Sprint

### Contas Recorrentes

Objetivos:

* modelagem das recorrências;
* regras de negócio;
* armazenamento das recorrências;
* geração automática das ocorrências financeiras;
* integração com movimentações.

---

## Futuras Sprints

* Objetivos Financeiros;
* Importação de Extratos;
* SQLite;
* PostgreSQL;
* Testes Automatizados;
* Autenticação;
* Docker;
* Deploy.

---

## Melhorias Arquiteturais Futuras

Quando o backend evoluir para ambiente de produção:

* geração automática de UUIDs;
* geração automática de created_at;
* separação entre modelos internos e modelos públicos (DTOs);
* padronização de timestamps;
* auditoria de alterações.
