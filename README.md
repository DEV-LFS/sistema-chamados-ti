<div align="center">

# 🛠️ Sistema de Chamados de TI

<img
  src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=40C3D6&center=true&vCenter=true&width=850&lines=Sistema+de+Chamados+de+TI;Python+%7C+FastAPI+%7C+SQLite;API+REST+e+testes+automatizados;Evoluindo+para+uma+aplicacao+Full-stack"
  alt="Apresentação animada do Sistema de Chamados de TI"
/>

**Registre, consulte e acompanhe chamados de suporte pelo terminal ou pela API REST.**

[![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-40C3D6?style=for-the-badge)](https://github.com/DEV-LFS/sistema-chamados-ti)
[![Testes locais](https://img.shields.io/badge/Testes_Locais-43_Aprovados-238636?style=for-the-badge&logo=pytest&logoColor=white)](tests/)
[![API](https://img.shields.io/badge/API-REST-0047F7?style=for-the-badge)](api.py)

[Como executar](#execucao) · [Regras de transição](#regras) · [Endpoints](#endpoints) · [Testes](#testes) · [Histórico](#historico)

</div>

---

## 📌 Sobre o projeto

O **Sistema de Chamados de TI** é um projeto de portfólio em Engenharia de Software desenvolvido em Python. A API REST, construída com FastAPI, e o terminal compartilham o banco SQLite e as regras de atualização dos chamados.

Um chamado começa em `Aberto` e passa por `Em andamento` e `Resolvido` antes do fechamento. Se alguém tentar fechar um chamado recém-aberto, a API responde com `HTTP 409` e mantém o status original. O terminal recusa a mesma operação e informa o motivo.

### 🎯 Objetivos

- Desenvolver conhecimentos práticos em Python.
- Aplicar conceitos de arquitetura e organização de software.
- Implementar operações CRUD e APIs REST.
- Trabalhar com bancos de dados relacionais.
- Definir e validar regras de negócio.
- Criar testes automatizados e documentar endpoints.
- Evoluir gradualmente para uma aplicação full-stack.
- Documentar a evolução do projeto no GitHub.

> **Escopo atual** — Aplicação educacional para execução local. A autenticação, as permissões de usuários e a interface web estão planejadas.

---

## 🚀 Tecnologias utilizadas

<div align="center">

  <img
    src="assets/tecnologias-pixel-art.png"
    alt="Insígnias pixel art das tecnologias utilizadas"
    width="960"
  />

  <p>
    <sub>Insígnias das tecnologias utilizadas no projeto.</sub>
  </p>

</div>

| Tecnologia | Aplicação no projeto |
|---|---|
| Python | Linguagem principal |
| FastAPI | Desenvolvimento da API REST |
| SQLite | Persistência dos chamados |
| SQL | Consultas e manipulação de dados |
| Pydantic | Modelos e validação de dados |
| Pytest | Execução dos testes automatizados |
| HTTPX | Dependência utilizada nos testes da API |
| Uvicorn | Servidor ASGI para execução local |
| Swagger / OpenAPI | Documentação interativa dos endpoints |
| Git / GitHub | Versionamento e histórico de evolução |

---

## ⚙️ Funcionalidades

| Funcionalidade | Descrição | Situação |
|---|---|---|
| Criar chamado | Cadastra uma solicitação técnica | ✅ |
| Listar chamados | Consulta os registros cadastrados | ✅ |
| Buscar por ID | Localiza um chamado específico | ✅ |
| Atualizar status | Modifica o estado de um chamado | ✅ |
| Excluir chamado | Remove um registro | ✅ |
| Persistência SQLite | Armazena os dados localmente | ✅ |
| Validação de entrada na API | Verifica os dados recebidos | ✅ |
| Regras de transição | API e terminal validam as mudanças de status com a mesma função | ✅ |
| Tratamento HTTP | Retorna códigos apropriados | ✅ |
| Swagger/OpenAPI | Documentação automática | ✅ |
| Testes automatizados | Verificação da API e do terminal | ✅ |
| Interface web | Interação visual pelo navegador | ⏳ |
| Autenticação | Identificação de usuários | ⏳ |
| Filtros e paginação | Consultas mais específicas | ⏳ |

---

<a id="regras"></a>

## 🔄 Fluxo dos chamados

O chamado avança uma etapa por vez. É permitido solicitar novamente o status atual, inclusive depois do fechamento.

```mermaid
flowchart LR
    A["Aberto"] --> B["Em andamento"]
    B --> C["Resolvido"]
    C --> D["Fechado"]

    classDef etapa fill:#09318D,stroke:#40C3D6,color:#FFFFFF,stroke-width:2px;
    class A,B,C,D etapa;
```

### Regras de transição

A [API](api.py) e o [terminal](main.py) usam a mesma função `transicao_permitida()`, definida em [`status_rules.py`](status_rules.py). Antes de gravar o novo status, as duas interfaces verificam se a mudança é permitida.

A linha indica o status atual e a coluna indica o destino. Os números correspondem às opções do menu do terminal.

| Status atual | 1 · Aberto | 2 · Em andamento | 3 · Resolvido | 4 · Fechado |
|---|---|---|---|---|
| Aberto | Manter | Avançar | Recusar | Recusar |
| Em andamento | Recusar | Manter | Avançar | Recusar |
| Resolvido | Recusar | Recusar | Manter | Avançar |
| Fechado | Recusar | Recusar | Recusar | Manter |

Uma transição recusada preserva o status gravado no banco. A API retorna `HTTP 409 Conflict` quando o destino existe, mas a mudança é proibida. Se o valor informado estiver fora dos quatro status aceitos, a API retorna `HTTP 422`.

---

## 🗂️ Estrutura do código

```text
sistema-chamados-ti/
│
├── assets/
│   └── tecnologias-pixel-art.png
│
├── tests/
│   ├── test_api.py
│   └── test_main.py
│
├── .gitignore
├── api.py
├── main.py
├── status_rules.py
├── requirements.txt
└── README.md
```

### Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `api.py` | Endpoints, modelos, validações e operações da API |
| `main.py` | Interface interativa executada pelo terminal |
| `status_rules.py` | Regras de transição compartilhadas pela API e pelo terminal |
| `assets/tecnologias-pixel-art.png` | Insígnias das tecnologias usadas no projeto |
| `tests/test_api.py` | Testes automatizados da API REST |
| `tests/test_main.py` | Testes de entradas do terminal, transições de status e persistência no SQLite |
| `requirements.txt` | Dependências Python do projeto |
| `.gitignore` | Exclusão de arquivos locais do versionamento |
| `README.md` | Documentação do projeto |

O arquivo `chamados.db` é utilizado localmente e não é versionado.

Ambientes virtuais, caches e arquivos temporários também são ignorados pelo Git.

---

## 🗄️ Modelo de dados

O projeto utiliza uma tabela chamada `chamados`.

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | INTEGER | Identificador do chamado |
| `titulo` | TEXT | Título da solicitação |
| `descricao` | TEXT | Detalhamento do problema |
| `categoria` | TEXT | Categoria do chamado |
| `prioridade` | TEXT | Baixa, Média ou Alta |
| `status` | TEXT | Estado atual |
| `data_criacao` | TEXT | Data e horário de criação |

### Estrutura SQL

```sql
CREATE TABLE IF NOT EXISTS chamados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    categoria TEXT NOT NULL,
    prioridade TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Aberto',
    data_criacao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

A tabela é criada automaticamente pela aplicação quando necessário.

---

<a id="endpoints"></a>

## 🌐 Endpoints da API

A API disponibiliza seis endpoints.

| Método | Endpoint | Operação |
|---|---|---|
| GET | `/` | Verificar funcionamento |
| GET | `/chamados` | Listar chamados |
| GET | `/chamados/{id_chamado}` | Buscar chamado por ID |
| POST | `/chamados` | Criar chamado |
| PATCH | `/chamados/{id_chamado}/status` | Atualizar status |
| DELETE | `/chamados/{id_chamado}` | Excluir chamado |

### Criar um chamado

**Requisição**

```http
POST /chamados
Content-Type: application/json
```

**Corpo JSON**

```json
{
  "titulo": "Computador sem internet",
  "descricao": "O computador não consegue acessar nenhum site.",
  "categoria": "Rede",
  "prioridade": "Alta"
}
```

A API cadastra o chamado com status inicial `Aberto` e retorna o registro criado com HTTP 201.

### Atualizar o status

O exemplo usa o chamado de ID `1`. Ao testar, use o `id` retornado na criação do seu chamado.

**Requisição**

```http
PATCH /chamados/1/status
Content-Type: application/json
```

**Corpo JSON**

```json
{
  "status": "Em andamento"
}
```

Se a transição for válida, o registro é atualizado e a API retorna HTTP 200.

### Transição proibida

Se o chamado já estiver `Fechado`, solicitar `Aberto` resulta em **HTTP 409 Conflict**. O chamado continua fechado.

```json
{
  "detail": "Transição de status não permitida: 'Fechado' para 'Aberto'."
}
```

### Códigos HTTP

| Código | Significado |
|---|---|
| 200 | Operação concluída |
| 201 | Chamado criado |
| 404 | Chamado não encontrado |
| 409 | Conflito nas regras de transição |
| 422 | Erro de validação |

---

<a id="testes"></a>

## 🧪 Testes automatizados

<div align="center">

![Testes locais com Pytest](https://img.shields.io/badge/Pytest-43_Testes_Aprovados-238636?style=for-the-badge&logo=pytest&logoColor=white)

</div>

### Resultado da execução local

| Interface | Casos aprovados | O que os testes verificam |
|---|---:|---|
| [API REST](tests/test_api.py) | 18 | Operações CRUD, validação de dados, códigos HTTP e transições de status |
| [Terminal](tests/test_main.py) | 25 | 16 combinações de status, 5 casos de ID inválido ou inexistente e 4 opções inválidas |
| **Total** | **43** | **0 falhas** |

Das 16 combinações de status, **3 avançam o chamado, 4 mantêm o estado atual e 9 são proibidas**. Os testes consultam o SQLite após cada tentativa e verificam se o terminal imprime a confirmação uma única vez nas operações permitidas.

Cada teste usa um banco SQLite temporário. O Pytest executa separadamente os cenários definidos com `@pytest.mark.parametrize`.

> A execução local de referência do commit [`e9c883a`](https://github.com/DEV-LFS/sistema-chamados-ti/commit/e9c883a3c3b4670532f7ecf2e51e798e6c35eada) terminou com **43 testes aprovados e 1 aviso de depreciação do Starlette**. Os selos registram esse resultado local. A integração com GitHub Actions está planejada.

### Executar os testes

Com as dependências instaladas, execute a suíte completa na raiz do projeto pelo PowerShell.

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

**Apenas os testes da API**

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_api.py -v
```

**Apenas os testes do terminal**

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_main.py -v
```

---

<a id="execucao"></a>

## 💻 Como executar o projeto

### Pré-requisitos

Os comandos abaixo usam Git e Python no PowerShell do Windows. A execução de referência usou Python 3.14.0.

### 1. Clonar o repositório

```powershell
git clone https://github.com/DEV-LFS/sistema-chamados-ti.git
cd sistema-chamados-ti
```

Para reproduzir a versão do [Pull Request #1](https://github.com/DEV-LFS/sistema-chamados-ti/pull/1), selecione a branch de desenvolvimento.

```powershell
git switch feature/status-transitions
```

### 2. Criar o ambiente virtual

```powershell
py -m venv .venv
```

### 3. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Iniciar a API REST

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --reload
```

O servidor local responde em [http://127.0.0.1:8000](http://127.0.0.1:8000).

### 5. Acessar a documentação

Com o servidor ativo, abra o [Swagger UI](http://127.0.0.1:8000/docs) para executar requisições ou consulte os modelos de dados e as respostas no [ReDoc](http://127.0.0.1:8000/redoc).

### 6. Executar a versão de terminal

O menu funciona de forma independente da API. Se o servidor estiver em execução, abra outro terminal na raiz do projeto.

```powershell
.\.venv\Scripts\python.exe main.py
```

O menu permite criar, listar, consultar, atualizar e excluir chamados.

---

<a id="historico"></a>

## 📈 Histórico de evolução

| Etapa | Evolução |
|---|---|
| 1 | Criação do sistema executado pelo terminal |
| 2 | Persistência inicial em arquivo JSON |
| 3 | Migração para SQLite |
| 4 | Implementação das operações CRUD |
| 5 | Criação da API REST com FastAPI |
| 6 | Documentação Swagger/OpenAPI |
| 7 | Validação de dados com Pydantic |
| 8 | Implementação de testes com Pytest |
| 9 | Criação de regras de transição de status |
| 10 | Testes de transições inválidas e HTTP 409 |
| 11 | Integração das regras à versão de terminal |
| 12 | Expansão da suíte para 21 testes locais |
| 13 | Centralização das regras de status usadas pela API e pelo terminal |
| 14 | Correção da confirmação duplicada e teste de regressão |
| 15 | Reutilização de uma fixture e de funções auxiliares nos testes do terminal |
| 16A | Testes de IDs e opções inválidas no terminal, totalizando 30 casos na suíte |
| 16B | Testes das 16 combinações de status, totalizando 43 casos na suíte |

### Teste de regressão da mensagem duplicada

Ao avançar um chamado para `Em andamento`, o terminal mostrava a confirmação duas vezes. O SQLite recebia apenas uma atualização. O teste [`test_terminal_permite_transicao_valida`](tests/test_main.py) já conferia o status salvo. Agora também conta as ocorrências da mensagem com `saida.count(...)` e falha se a confirmação aparecer mais de uma vez.

---

## 🧭 Plano de desenvolvimento

### Back-end

- [x] Compartilhar as regras de transição de status entre a API e o terminal.
- [x] Refatorar a preparação dos testes do terminal com uma fixture.
- [x] Testar as 16 combinações de status e as entradas inválidas do terminal.
- [ ] Padronizar as validações de criação de chamados na API e no terminal.
- [ ] Evitar que atualizações simultâneas sobrescrevam uma alteração recente no mesmo chamado.
- [ ] Implementar filtros por categoria, prioridade e status.
- [ ] Adicionar paginação à listagem.
- [ ] Avaliar autenticação e permissões.
- [ ] Implementar integração contínua com GitHub Actions.

### Front-end

- [ ] Estruturar a interface web.
- [ ] Criar dashboard de chamados.
- [ ] Implementar formulário de abertura.
- [ ] Exibir listagem e detalhes dos chamados.
- [ ] Integrar as ações à API REST.
- [ ] Adicionar indicadores e filtros.
- [ ] Implementar feedback visual de erros e validações.

### Evoluções futuras

- [ ] Avaliar migração para PostgreSQL.
- [ ] Preparar o deploy.
- [ ] Documentar a arquitetura full-stack.
- [ ] Adicionar demonstração visual do sistema.

---

## 👨‍💻 Autor

**Luis Felipe Sebastião**

Estudante de **Ciência da Computação na Faculdade Impacta de Tecnologia**, com foco em desenvolvimento back-end e Engenharia de Software.

Este projeto está sendo desenvolvido como parte da minha evolução técnica e construção de portfólio profissional.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-DEV--LFS-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DEV-LFS)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Luis_Felipe-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/luis-felipe-sebastiao/)
[![Portfólio](https://img.shields.io/badge/Portfolio-Acessar-0047F7?style=for-the-badge&logo=vercel&logoColor=white)](https://portfolio-dev-lfs.vercel.app/)

---

<img
  src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=3500&pause=1200&color=40C3D6&center=true&vCenter=true&width=700&lines=Desenvolvimento+incremental;Codigo%2C+testes+e+evolucao+continua"
  alt="Mensagem animada de encerramento"
/>

**Projeto em desenvolvimento contínuo.**

</div>
