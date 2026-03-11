# Projeto Integrador – CAGED Goiás

Dashboard do mercado de trabalho em Goiás com dados do CAGED (Base dos Dados).

---

## Estrutura

```
projeto_integrador/
├── app.py                      # Dashboard (lê dados/*.csv)
├── requirements.txt
├── teste_google.py             # Teste de conexão BigQuery (microdados_antigos)
├── dados/
│   ├── evolucao_anual.csv
│   ├── nivel_instrucao.csv
│   ├── faixa_etaria.csv
│   ├── tipo_movimentacao.csv
│   └── tipo_estabelecimento.csv
├── exportar_csvs.py            # Gera os CSVs a partir do Parquet
├── busca_caged_goias_todos_anos.py   # Busca dados no BigQuery (ano a ano)
├── *.parquet                   # Dados brutos (gerados pela busca; fonte dos CSVs)
└── .gitignore
```

---

## Fluxo

1. **Buscar dados:** `python busca_caged_goias_todos_anos.py` → gera o Parquet (BigQuery, GO, 2007–2024).
2. **Gerar CSVs:** `python exportar_csvs.py` → lê o Parquet e gera os 5 CSVs em **dados/**.
3. **Dashboard:** `python -m streamlit run app.py` → abre o app em http://localhost:8501.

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

# 3. Abrir dashboard
python -m streamlit run app.py
```

---

## Configuração

- **Projeto GCP (billing):** `projeto-integrador-489711`
- **Fonte:** Base dos Dados – `br_me_caged.microdados_antigos`
- **UF:** GO | **Anos:** 2007–2024 (editável no topo de `busca_caged_goias_todos_anos.py`)
