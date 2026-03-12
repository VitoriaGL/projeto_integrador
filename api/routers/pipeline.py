"""
Endpoints para atualização periódica dos dados (pipeline).
Permite disparar busca no BigQuery e regeneração dos CSVs.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import subprocess
from pathlib import Path

router = APIRouter(prefix="/pipeline", tags=["Pipeline"])

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def _run_script(script_name: str) -> tuple[bool, str]:
    """Executa script Python no diretório do projeto. Retorna (sucesso, mensagem)."""
    script_path = BASE_DIR / script_name
    if not script_path.exists():
        return False, f"Script não encontrado: {script_name}"
    try:
        result = subprocess.run(
            ["python", str(script_path)],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            timeout=3600,
        )
        out = (result.stdout or "") + (result.stderr or "")
        if result.returncode != 0:
            return False, out or f"Exit code {result.returncode}"
        return True, out or "OK"
    except subprocess.TimeoutExpired:
        return False, "Timeout (1h) excedido."
    except Exception as e:
        return False, str(e)


class PipelineResponse(BaseModel):
    step: str
    success: bool
    message: str


@router.post("/exportar-csvs", response_model=PipelineResponse)
def exportar_csvs():
    """
    Regenera os CSVs em dados/ a partir do Parquet existente.
    Use após ter o Parquet (ex.: após rodar busca ou receber dump).
    """
    ok, msg = _run_script("exportar_csvs.py")
    return PipelineResponse(step="exportar_csvs", success=ok, message=msg.strip() or ("OK" if ok else "Erro"))


@router.post("/busca-caged", response_model=PipelineResponse)
def busca_caged():
    """
    Dispara a busca completa no BigQuery (ano a ano) e gera o Parquet.
    Operação longa; pode ser executada em background.
    Requer: billing GCP configurado (basedosdados).
    """
    ok, msg = _run_script("busca_caged_goias_todos_anos.py")
    return PipelineResponse(step="busca_caged", success=ok, message=msg.strip() or ("OK" if ok else "Erro"))


@router.post("/atualizar-tudo", response_model=list[PipelineResponse])
def atualizar_tudo():
    """
    Executa em sequência: 1) Busca CAGED BigQuery → Parquet, 2) Exportar CSVs.
    Use para atualização periódica completa (ex.: cron semanal).
    """
    responses = []
    ok1, msg1 = _run_script("busca_caged_goias_todos_anos.py")
    responses.append(PipelineResponse(step="busca_caged", success=ok1, message=msg1.strip() or "OK"))
    if not ok1:
        return responses
    ok2, msg2 = _run_script("exportar_csvs.py")
    responses.append(PipelineResponse(step="exportar_csvs", success=ok2, message=msg2.strip() or "OK"))
    return responses
