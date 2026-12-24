<picture>
  <source media="(max-width: 600px)" srcset="docs/capa-m.svg">
  <img src="docs/capa.svg" width="100%" alt="Bestiário de D&amp;D 5e: 325 monstros para pesquisar, filtrar e comparar">
</picture>

Site, API e menu de terminal para pesquisar os monstros de Dungeons & Dragons 5ª edição. Os dados vêm da API pública **Open5e** e ficam num **banco local**.

`Python` · `FastAPI` · `SQLite` · `pandas` · `Jinja2` · `pytest`

![Aba Relatórios com filtros, resumo e tabela comparando os tipos de monstro](docs/relatorios.png)

## O problema

A ficha de um monstro tem muita informação dentro de texto corrido: dano, condições, testes de resistência. Assim é difícil responder perguntas como "quais monstros derrubam o alvo?" ou "que tipo aguenta mais dano?". Aqui esses dados viram **campos do banco**, que dá para filtrar e somar.

## Como funciona

```mermaid
flowchart TD
    A["API Open5e (SRD 2014)"] --> B["Lê campos prontos e extrai o resto do texto"]
    B --> C["Banco SQLite"]
    C --> D["consultas.py"]
    D --> E["Site"]
    D --> F["API JSON"]
    D --> G["Terminal"]
```

### Site

- **Relatórios:** dez filtros, faixa de desafio, comparação por sete dimensões e seis atalhos prontos.
- **Pesquisar:** coloca fichas lado a lado para comparar.
- **Todos os monstros:** os 325 numa tabela que dá para ordenar.

![Aba Pesquisar com as fichas do Adult Red Dragon e do Goblin lado a lado](docs/pesquisar.png)

### API

Seis endpoints só de leitura. A documentação para testar fica em `/docs`. O contrato está em [`openapi.yaml`](openapi.yaml).

| Endpoint | O que devolve |
|---|---|
| `GET /api/v1/monstros` | Lista filtrada, ordenada e paginada |
| `GET /api/v1/monstros/{nome}` | Ficha completa, com ações, ataques e efeitos |
| `GET /api/v1/ataques` | Ataques, ordenados por acerto ou dano |
| `GET /api/v1/comparacoes` | Médias por tipo, ambiente, condição e outras |
| `GET /api/v1/resumo` | Seis números do recorte atual |
| `GET /api/v1/vocabulario` | Valores aceitos em cada filtro |

### Terminal

`uv run python main.py` abre um menu: busca por nome, filtro por tipo ou desafio, sincronização e sete relatórios.

## Decisões técnicas

| Decisão | Por quê |
|---|---|
| Só o `consultas.py` lê o banco | Site, API e relatórios mostram os mesmos números |
| Dano tirado do texto da ação, com o campo da API como reserva | O campo de dano da API erra |
| Um teste compara a API gerada com o `openapi.yaml` | A documentação não fica diferente do código sem ninguém ver |
| Filtros com lista fixa de nomes e valores conferidos no banco | Um filtro inválido é recusado |
| Sincronizar de novo não duplica registros | Dá para atualizar o banco quando quiser |
| Site montado no servidor, sem etapa de build | Funciona como formulário comum, mesmo sem JavaScript |

## Como rodar

Precisa do [uv](https://docs.astral.sh/uv/). O projeto usa Python 3.13. A Open5e é gratuita e não pede chave.

```bash
git clone https://github.com/ArthurFigg/Bestiario_dEd_python.git
cd Bestiario_dEd_python
uv sync
uv run python sincronizar_banco.py
uv run uvicorn web.app:app --reload
```

O penúltimo comando baixa os monstros e cria o banco. Faça isso antes de usar o site. Depois abra `http://127.0.0.1:8000`.

Para subir só a API: `uv run uvicorn api.app:app --reload`.

Para ver os relatórios no terminal: `uv run python -m bestiario.relatorios`.

<details>
<summary>Modelo de dados (8 tabelas)</summary>

```mermaid
erDiagram
    monstros ||--o{ acoes : "tem"
    monstros ||--o{ monstro_interacao_dano : "reage a dano"
    monstros ||--o{ monstro_imunidade_condicao : "é imune a"
    monstros ||--o{ monstro_ambiente : "habita"
    monstros ||--o{ monstro_pericia : "tem perícia"
    acoes ||--o{ ataques : "desfere"
    acoes ||--o{ efeitos : "impõe"
```

A lista completa de colunas está em `bestiario/banco.py`. Os valores ficam em inglês, como vêm da API (`fire`, `dragon`, `prone`).

</details>

## Testes

```bash
uv run pytest
```

307 testes. Eles usam um banco de teste e não chamam a API de verdade.

## Limites

- A média de dano conta só o dano principal. A mordida do Adult Red Dragon entra como 19, não 26.
- CD, condição e área saem só da leitura do texto. Algum efeito pode escapar.
- Tipos, condições e ambientes aparecem em inglês.
- Há um `render.yaml` para publicar no Render, mas aqui não há link de uma versão no ar.

---

<sub><a href="https://github.com/ArthurFigg">ver o perfil</a></sub>
