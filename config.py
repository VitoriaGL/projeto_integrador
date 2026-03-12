"""
Configuração central do Mercado Goiano Analytics.
"""
from pathlib import Path

# Caminhos base
BASE_DIR = Path(__file__).resolve().parent
PASTA_DADOS = BASE_DIR / "dados"
PARQUET_PRINCIPAL = BASE_DIR / "caged_goias_movimentos_todos_anos.parquet"
PARQUET_FALLBACK = BASE_DIR / "caged_goias_movimentos.parquet"

# Arquivos de dados agregados
ARQUIVOS_CSV = {
    "evolucao": PASTA_DADOS / "evolucao_anual.csv",
    "instrucao": PASTA_DADOS / "nivel_instrucao.csv",
    "faixa_etaria": PASTA_DADOS / "faixa_etaria.csv",
    "movimentacao": PASTA_DADOS / "tipo_movimentacao.csv",
    "estabelecimento": PASTA_DADOS / "tipo_estabelecimento.csv",
}

# API
API_TITLE = "Mercado Goiano Analytics"
API_VERSION = "1.0.0"
