# 🌅 Projeto Horizonte

# 💰 Controle Financeiro

> *Projeto de engenharia de software que desenvolve um sistema de controle financeiro em Python, documentando desde as decisões arquiteturais até a evolução de cada versão.*

---

## 🚧 Status do Projeto

🟢 **Versão Atual:** `v0.1.0`

✅ Backend concluído

✅ Persistência JSON

✅ Documentação inicial

✅ Primeira publicação no GitHub

🚀 Em evolução contínua.

---

# 📖 Sobre o Projeto

O **Controle Financeiro** é um dos projetos do **Projeto Horizonte**, iniciativa criada para desenvolver software de forma incremental, transformando cada etapa do desenvolvimento em aprendizado, documentação e evolução técnica.

O objetivo não é apenas construir um sistema funcional.

É construir um software cuja história também possa ser acompanhada.

Cada Sprint representa uma nova versão.

Cada versão registra uma evolução.

---

# 🎯 Objetivos

* 💰 Desenvolver um sistema completo de controle financeiro.
* 🏗️ Aplicar princípios de engenharia de software.
* 📚 Manter documentação viva durante todo o desenvolvimento.
* 🧩 Evoluir a arquitetura continuamente.
* 💼 Construir um portfólio baseado em projetos reais.

---

# ✨ Funcionalidades

## 📂 Categorias

* ✅ Cadastro
* ✅ Consulta

## 💳 Movimentações

* ✅ Cadastro
* ✅ Consulta

## 📊 Resumo Financeiro

* ✅ Entradas
* ✅ Saídas
* ✅ Saldo consolidado

---

# 🛠️ Tecnologias

| Tecnologia  | Utilização            |
| ----------- | --------------------- |
| 🐍 Python   | Linguagem principal   |
| ⚡ FastAPI   | API REST              |
| 📦 Pydantic | Modelagem e validação |
| 🗂️ JSON    | Persistência inicial  |
| 🌱 Git      | Versionamento         |
| 🐙 GitHub   | Publicação            |

---

# 🏛️ Arquitetura

O backend foi organizado em camadas para manter responsabilidades bem definidas e facilitar futuras evoluções.

```text
backend/
│
├── models/
├── services/
├── persistencia/
├── dados/
├── enums/
├── config.py
└── main.py
```

Essa organização permite substituir a persistência em JSON por SQLite ou PostgreSQL sem alterar a lógica de negócio.

---

# 🗺️ Roadmap

## 🔄 Próxima Sprint

* ♻️ Contas recorrentes

## 📌 Futuras evoluções

* 🎯 Objetivos financeiros
* 📄 Importação de extratos
* 🗄️ SQLite
* 🐘 PostgreSQL
* 🧪 Testes automatizados
* 🔐 Autenticação
* 🐳 Docker
* ☁️ Deploy

---

# 📚 Documentação

Toda a evolução do projeto é registrada.

* 📜 CHANGELOG
* 📝 Desenvolvimento
* 🧭 Roadmap
* 📖 Glossário

---

# 🚀 Como executar

### 1️⃣ Clone o projeto

```bash
git clone https://github.com/viniciussandradee/controle-financeiro.git
```

### 2️⃣ Entre na pasta

```bash
cd controle-financeiro/backend
```

### 3️⃣ Crie o ambiente virtual

```bash
python -m venv .venv
```

### 4️⃣ Ative o ambiente

Linux

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

### 5️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

### 6️⃣ Execute

```bash
uvicorn main:app --reload
```

A documentação da API estará disponível em:

```text
http://127.0.0.1:8000/docs
```

---

# 🧠 Metodologia

O Projeto Horizonte segue um fluxo incremental.

```text
Planejamento
      ↓
Implementação
      ↓
Validação
      ↓
Revisão Técnica
      ↓
Documentação
      ↓
Versionamento
      ↓
Publicação
      ↓
Apresentação
```

Nenhuma Sprint é considerada concluída antes de percorrer todas essas etapas.

---

# 📌 Versão Atual

🏷️ **v0.1.0**

Primeira versão funcional do backend.

---

# 📄 Licença

A licença será definida antes da versão **v1.0.0**.

---

# 👨‍💻 Autor

**Vinicius Andrade**

Projeto desenvolvido como parte do **Projeto Horizonte**, iniciativa voltada ao estudo e aplicação prática de Engenharia de Software através da construção incremental de sistemas reais.

⭐ Se este projeto despertar seu interesse, fique à vontade para acompanhar sua evolução.
