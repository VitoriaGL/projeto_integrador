"""
Carregamento dos dados agregados do CAGED para a API.
"""
import pandas as pd
from pathlib import Path
from sys import path as sys_path

# Garante que config está no path quando rodamos via uvicorn
_root = Path(__file__).resolve().parent.parent.parent
if str(_root) not in sys_path:
    sys_path.insert(0, str(_root))

from config import PASTA_DADOS, ARQUIVOS_CSV


def _read_csv_safe(filepath: Path) -> pd.DataFrame | None:
    if not filepath.exists():
        return None
    return pd.read_csv(filepath)


def load_evolucao() -> pd.DataFrame | None:
    return _read_csv_safe(ARQUIVOS_CSV["evolucao"])


def load_nivel_instrucao() -> pd.DataFrame | None:
    return _read_csv_safe(ARQUIVOS_CSV["instrucao"])


def load_faixa_etaria() -> pd.DataFrame | None:
    return _read_csv_safe(ARQUIVOS_CSV["faixa_etaria"])


def load_movimentacao() -> pd.DataFrame | None:
    return _read_csv_safe(ARQUIVOS_CSV["movimentacao"])


def load_estabelecimento() -> pd.DataFrame | None:
    return _read_csv_safe(ARQUIVOS_CSV["estabelecimento"])


def load_all() -> dict[str, pd.DataFrame | None]:
    return {
        "evolucao": load_evolucao(),
        "instrucao": load_nivel_instrucao(),
        "faixa_etaria": load_faixa_etaria(),
        "movimentacao": load_movimentacao(),
        "estabelecimento": load_estabelecimento(),
    }


def get_metricas_gerais() -> dict | None:
    """Retorna métricas resumidas para o dashboard."""
    evol = load_evolucao()
    if evol is None or evol.empty:
        return None
    total_registros = int(evol["total"].sum())
    ano_min = int(evol["ano"].min())
    ano_max = int(evol["ano"].max())
    media_ano = int(evol["total"].mean())
    return {
        "total_registros": total_registros,
        "ano_inicio": ano_min,
        "ano_fim": ano_max,
        "periodo": f"{ano_min}-{ano_max}",
        "anos_analisados": len(evol),
        "media_por_ano": media_ano,
    }
