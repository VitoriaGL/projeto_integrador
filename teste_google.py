import basedosdados as bd

# SEU PROJECT ID
MEU_PROJETO = "projeto-integrador-489711"

print(f" Testando conexão com projeto: {MEU_PROJETO}")

# Use microdados_antigos (tabela microdados nao existe em US / exige regiao SA)
query = """
SELECT ano, COUNT(*) as total
FROM `basedosdados.br_me_caged.microdados_antigos`
WHERE sigla_uf = 'GO'
  AND ano = 2019
GROUP BY ano
"""

try:
    print(" Executando consulta...")
    df = bd.read_sql(query, billing_project_id=MEU_PROJETO)
    print("CONEXÃO FUNCIONOU!")
    print(df)
except Exception as e:
    print(f" Erro: {e}")