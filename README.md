# Mercado Goiano Analytics

Plataforma SaaS que transforma dados brutos do **CAGED** (Goiás) em **inteligência acionável**, com interface amigável e escala para atualizações periódicas.

- **Dashboard**: visão geral, evolução anual, perfis (instrução e faixa etária), movimentação e estabelecimento, dados brutos.
- **API REST**: métricas e dados agregados para integrações e automação.
- **Pipeline**: atualização dos dados (BigQuery → Parquet → CSVs) via script ou API.

---

## Estrutura

```
projeto_integrador/
├── app.py                          # Dashboard Streamlit (Mercado Goiano Analytics)
├── config.py                       # Configuração central (caminhos, API)
├── requirements.txt
├── api/
│   ├── main.py                     # FastAPI app
│   ├── routers/
│   │   ├── analytics.py            # GET /analytics/metricas, /evolucao, etc.
│   │   └── pipeline.py            # POST /pipeline/exportar-csvs, /atualizar-tudo
│   └── services/
│       └── data_loader.py         # Carregamento dos CSVs
├── .streamlit/
│   └── config.toml                # Tema e configuração do Streamlit
├── dados/
│   ├── evolucao_anual.csv
│   ├── nivel_instrucao.csv
│   ├── faixa_etaria.csv
│   ├── tipo_movimentacao.csv
│   └── tipo_estabelecimento.csv
├── exportar_csvs.py                # Gera os CSVs a partir do Parquet
├── busca_caged_goias_todos_anos.py  # Busca dados no BigQuery (ano a ano)
├── teste_google.py                 # Teste de conexão BigQuery
├── *.parquet                       # Dados brutos (fonte dos CSVs)
└── .gitignore
```

---

## Fluxo de dados

1. **Buscar dados:** `python busca_caged_goias_todos_anos.py` → gera o Parquet (BigQuery, GO, 2007–2024).
2. **Gerar CSVs:** `python exportar_csvs.py` → lê o Parquet e gera os 5 CSVs em **dados/**.
3. **Dashboard:** `python -m streamlit run app.py` → http://localhost:8501.
4. **API:** `python -m uvicorn api.main:app --reload` → http://localhost:8000 (docs em `/docs`).

---

## Comandos

```powershell
cd projeto_integrador

# Instalar dependências
python -m pip install -r requirements.txt

# (Opcional) Testar conexão com BigQuery
python teste_google.py

# 1. Buscar dados (gera Parquet)
python busca_caged_goias_todos_anos.py

# 2. Gerar CSVs em dados/
python exportar_csvs.py

# 3. Dashboard
python -m streamlit run app.py

# 4. API (em outro terminal)
python -m uvicorn api.main:app --reload --host 0.0.0.0
```

---

## API – Endpoints principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/analytics/metricas` | Métricas resumidas (total, período, média/ano) |
| GET | `/analytics/evolucao` | Evolução anual (lista de anos e totais) |
| GET | `/analytics/nivel-instrucao` | Distribuição por grau de instrução |
| GET | `/analytics/faixa-etaria` | Distribuição por faixa etária |
| GET | `/analytics/movimentacao` | Tipos de movimentação (admissão/desligamento) |
| GET | `/analytics/estabelecimento` | Tipos de estabelecimento (CNPJ/CEI) |
| POST | `/pipeline/exportar-csvs` | Regenera os CSVs a partir do Parquet |
| POST | `/pipeline/busca-caged` | Executa a busca no BigQuery e gera Parquet |
| POST | `/pipeline/atualizar-tudo` | Busca + exportar CSVs em sequência |

Documentação interativa: **http://localhost:8000/docs**

---

## Atualizações periódicas (escala)

- **Manual:** rodar `python busca_caged_goias_todos_anos.py` e em seguida `python exportar_csvs.py`.
- **Via API:** `POST /pipeline/atualizar-tudo` (ex.: agendado por cron ou orquestrador).
- **Agendamento (exemplo em Linux/macOS):** adicionar ao crontab para rodar semanalmente:
  ```bash
  0 3 * * 0 cd /caminho/projeto_integrador && python busca_caged_goias_todos_anos.py && python exportar_csvs.py
  ```
- No Windows: usar **Agendador de Tarefas** para executar um script `.bat` ou `python` que chame os dois scripts acima.

---

## Configuração

- **Projeto GCP (billing):** `projeto-integrador-489711`
- **Fonte:** Base dos Dados – `br_me_caged.microdados_antigos`
- **UF:** GO | **Anos:** 2007–2024 (editável no topo de `busca_caged_goias_todos_anos.py`)

---

Projeto Integrador – PUC Goiás | Mercado Goiano Analytics
