"""
Endpoints de analytics do Mercado Goiano Analytics.
"""
from fastapi import APIRouter, HTTPException
from api.services.data_loader import (
    load_evolucao,
    load_nivel_instrucao,
    load_faixa_etaria,
    load_movimentacao,
    load_estabelecimento,
    get_metricas_gerais,
)

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/metricas")
def metricas_gerais():
    """Métricas resumidas: total de registros, período, média por ano."""
    m = get_metricas_gerais()
    if m is None:
        raise HTTPException(status_code=503, detail="Dados não disponíveis. Execute o pipeline de dados.")
    return m


@router.get("/evolucao")
def evolucao_anual():
    """Evolução anual do total de movimentos (admissões/desligamentos)."""
    df = load_evolucao()
    if df is None or df.empty:
        raise HTTPException(status_code=503, detail="Dados de evolução não disponíveis.")
    return df.to_dict(orient="records")


@router.get("/nivel-instrucao")
def nivel_instrucao():
    """Distribuição por grau de instrução."""
    df = load_nivel_instrucao()
    if df is None or df.empty:
        raise HTTPException(status_code=503, detail="Dados de instrução não disponíveis.")
    return df.to_dict(orient="records")


@router.get("/faixa-etaria")
def faixa_etaria():
    """Distribuição por faixa etária."""
    df = load_faixa_etaria()
    if df is None or df.empty:
        raise HTTPException(status_code=503, detail="Dados de faixa etária não disponíveis.")
    return df.to_dict(orient="records")


@router.get("/movimentacao")
def movimentacao():
    """Tipos de movimentação (admissão/desligamento)."""
    df = load_movimentacao()
    if df is None or df.empty:
        raise HTTPException(status_code=503, detail="Dados de movimentação não disponíveis.")
    return df.to_dict(orient="records")


@router.get("/estabelecimento")
def estabelecimento():
    """Tipos de estabelecimento (CNPJ/CEI)."""
    df = load_estabelecimento()
    if df is None or df.empty:
        raise HTTPException(status_code=503, detail="Dados de estabelecimento não disponíveis.")
    return df.to_dict(orient="records")
