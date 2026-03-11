"""
Busca dados do CAGED para Goiás de TODOS os anos disponíveis (ano a ano)
e gera um único Parquet com tudo.
Evita LIMIT para não ficar só com um ano (ex.: 2007).
"""

import basedosdados as bd
import pandas as pd
from pathlib import Path

# -----------------------------------------------------------------------------
# Configuração
# -----------------------------------------------------------------------------
BILLING_PROJECT_ID = "projeto-integrador-489711"
UF = "GO"
# Anos a buscar (microdados_antigos costuma ter ~2003 até ~2019/2020)
ANO_INICIO = 2007
ANO_FIM = 2024
ARQUIVO_SAIDA = "caged_goias_movimentos_todos_anos.parquet"

# Query base (uma vez por ano, sem LIMIT)
QUERY_BASE = """
SELECT
    dados.ano AS ano,
    dados.mes AS mes,
    dados.sigla_uf AS sigla_uf,
    diretorio_sigla_uf.nome AS sigla_uf_nome,
    dados.admitidos_desligados AS admitidos_desligados,
    dados.tipo_estabelecimento AS tipo_estabelecimento,
    dados.tipo_movimentacao_desagregado AS tipo_movimentacao_desagregado,
    dados.faixa_emprego_inicio_janeiro AS faixa_emprego_inicio_janeiro,
    dados.tempo_emprego AS tempo_emprego,
    dados.quantidade_horas_contratadas AS quantidade_horas_contratadas,
    dados.salario_mensal AS salario_mensal,
    dados.saldo_movimentacao AS saldo_movimentacao,
    dados.grau_instrucao AS grau_instrucao,
    dados.idade AS idade
FROM `basedosdados.br_me_caged.microdados_antigos` AS dados
LEFT JOIN (
    SELECT DISTINCT sigla, nome
    FROM `basedosdados.br_bd_diretorios_brasil.uf`
) AS diretorio_sigla_uf
    ON dados.sigla_uf = diretorio_sigla_uf.sigla
WHERE dados.sigla_uf = '{uf}'
    AND dados.ano = {ano}
ORDER BY dados.ano, dados.mes
"""


def main():
    print("🚀 Buscando CAGED Goiás – TODOS os anos (sem limite por ano)")
    print(f"   UF: {UF} | Anos: {ANO_INICIO} a {ANO_FIM}")
    print()

    listas_df = []
    anos_com_dados = []

    for ano in range(ANO_INICIO, ANO_FIM + 1):
        query = QUERY_BASE.format(uf=UF, ano=ano)
        try:
            print(f"   📅 {ano}...", end=" ", flush=True)
            df_ano = bd.read_sql(query, billing_project_id=BILLING_PROJECT_ID)
            n = len(df_ano)
            if n == 0:
                print("0 registros")
                continue
            listas_df.append(df_ano)
            anos_com_dados.append(ano)
            print(f"{n:,} registros")
        except Exception as e:
            print(f"Erro: {e}")

    if not listas_df:
        print("\n⚠️ Nenhum dado encontrado para nenhum ano.")
        return

    print("\n📦 Concatenando e salvando...")
    df = pd.concat(listas_df, ignore_index=True)
    df = df.sort_values(["ano", "mes"]).reset_index(drop=True)

    pasta = Path(__file__).resolve().parent
    out_path = pasta / ARQUIVO_SAIDA
    df.to_parquet(out_path, index=False)

    # Cópia com nome usado pelo dashboard (app_mercado_trabalho_go.py)
    copia_dashboard = pasta / "caged_goias_movimentos.parquet"
    df.to_parquet(copia_dashboard, index=False)

    print(f"\n✅ Total: {len(df):,} registros")
    print(f"   Anos com dados: {anos_com_dados}")
    print(f"   Salvo em: {out_path}")
    print(f"   Cópia para o dashboard: {copia_dashboard}")

    # Resumo por ano
    print("\n📈 Registros por ano:")
    for ano, total in df["ano"].value_counts().sort_index().items():
        print(f"   {int(ano)}: {total:,}")


if __name__ == "__main__":
    main()
