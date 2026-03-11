"""
Gera os CSVs na pasta dados/ a partir do Parquet do CAGED Goiás.
Rode após buscar os dados: python exportar_csvs.py
"""
import pandas as pd
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent / "dados"
# Usa o Parquet com todos os anos (ou o outro se este não existir)
PARQUET = Path(__file__).resolve().parent / "caged_goias_movimentos_todos_anos.parquet"
PARQUET_FALLBACK = Path(__file__).resolve().parent / "caged_goias_movimentos.parquet"


def main():
    if PARQUET.exists():
        df = pd.read_parquet(PARQUET)
    elif PARQUET_FALLBACK.exists():
        df = pd.read_parquet(PARQUET_FALLBACK)
    else:
        print("Nenhum Parquet encontrado. Rode antes: python busca_caged_goias_todos_anos.py")
        return

    PASTA_DADOS.mkdir(exist_ok=True)
    print(f"Gerando CSVs em {PASTA_DADOS} a partir de {len(df):,} registros...")

    # 1. Evolução anual
    evolucao = df.groupby("ano").size().reset_index(name="total")
    evolucao.to_csv(PASTA_DADOS / "evolucao_anual.csv", index=False)
    print("   evolucao_anual.csv")

    # 2. Nível de instrução (grau_instrucao)
    nivel = df["grau_instrucao"].value_counts().reset_index()
    nivel.columns = ["grau_instrucao", "total"]
    nivel.to_csv(PASTA_DADOS / "nivel_instrucao.csv", index=False)
    print("   nivel_instrucao.csv")

    # 3. Faixa etária (idade em faixas)
    df_idade = df.dropna(subset=["idade"]).copy()
    df_idade["faixa_etaria"] = pd.cut(
        df_idade["idade"].astype(int),
        bins=[0, 17, 24, 34, 44, 54, 64, 120],
        labels=["14-17", "18-24", "25-34", "35-44", "45-54", "55-64", "65+"],
    )
    faixa = df_idade["faixa_etaria"].value_counts().sort_index().reset_index()
    faixa.columns = ["faixa_etaria", "total"]
    faixa.to_csv(PASTA_DADOS / "faixa_etaria.csv", index=False)
    print("   faixa_etaria.csv")

    # 4. Tipo movimentação (admitidos_desligados + tipo_movimentacao_desagregado)
    tipo_mov = df["admitidos_desligados"].value_counts().reset_index()
    tipo_mov.columns = ["codigo", "total"]
    tipo_mov.to_csv(PASTA_DADOS / "tipo_movimentacao.csv", index=False)
    print("   tipo_movimentacao.csv")

    # 5. Tipo estabelecimento
    tipo_est = df["tipo_estabelecimento"].value_counts().reset_index()
    tipo_est.columns = ["codigo", "total"]
    tipo_est.to_csv(PASTA_DADOS / "tipo_estabelecimento.csv", index=False)
    print("   tipo_estabelecimento.csv")

    print("Concluído.")


if __name__ == "__main__":
    main()
