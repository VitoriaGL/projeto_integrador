"""
Análise do Mercado de Trabalho em Goiás - CAGED.
Dashboard sem emojis, lê CSVs da pasta dados/.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime

# ============================================
# CONFIGURACAO DA PAGINA
# ============================================
st.set_page_config(
    page_title="Análise do Mercado de Trabalho - Goiás",
    layout="wide"
)

# ============================================
# TITULO
# ============================================
st.title("Análise do Mercado de Trabalho em Goiás")
st.markdown("Fonte: CAGED (Cadastro Geral de Empregados e Desempregados)")
st.markdown("---")

# ============================================
# CARREGAR DADOS
# ============================================
PASTA_DADOS = Path(__file__).resolve().parent / "dados"


@st.cache_data
def carregar_dados():
    """Carrega todos os CSVs da pasta dados/"""
    dados = {}
    dados["evolucao"] = pd.read_csv(PASTA_DADOS / "evolucao_anual.csv")
    dados["instrucao"] = pd.read_csv(PASTA_DADOS / "nivel_instrucao.csv")
    dados["faixa_etaria"] = pd.read_csv(PASTA_DADOS / "faixa_etaria.csv")
    dados["movimentacao"] = pd.read_csv(PASTA_DADOS / "tipo_movimentacao.csv")
    dados["estabelecimento"] = pd.read_csv(PASTA_DADOS / "tipo_estabelecimento.csv")
    return dados


with st.spinner("Carregando dados..."):
    dados = carregar_dados()

st.success("Dados carregados com sucesso.")

# ============================================
# METRICAS PRINCIPAIS
# ============================================
st.header("Visão Geral")

col1, col2, col3, col4 = st.columns(4)

with col1:
    total_registros = dados["evolucao"]["total"].sum()
    st.metric(
        label="Total de Registros",
        value=f"{total_registros:,.0f}".replace(",", ".")
    )

with col2:
    anos = f"{int(dados['evolucao']['ano'].min())} - {int(dados['evolucao']['ano'].max())}"
    st.metric(label="Período", value=anos)

with col3:
    total_anos = len(dados["evolucao"])
    st.metric(label="Anos Analisados", value=total_anos)

with col4:
    media_ano = int(dados["evolucao"]["total"].mean())
    st.metric(label="Média por Ano", value=f"{media_ano:,.0f}".replace(",", "."))

st.markdown("---")

# ============================================
# GRAFICO 1: EVOLUCAO ANUAL
# ============================================
st.header("Evolução Anual: Total de Movimentos")

fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=dados["evolucao"]["ano"],
    y=dados["evolucao"]["total"],
    name="Total de Movimentos",
    line=dict(color="blue", width=3),
    mode="lines+markers"
))
fig1.update_layout(
    title="Evolução do Mercado de Trabalho em Goiás",
    xaxis=dict(title="Ano", tickmode="linear", dtick=1),
    yaxis=dict(title="Total de Movimentos"),
    hovermode="x unified",
    legend=dict(x=0.01, y=0.99)
)
st.plotly_chart(fig1, width="stretch")

# ============================================
# GRAFICOS EM COLUNAS
# ============================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Contratações por Nível de Instrução")

    mapa_instrucao = {
        "01": "Analfabeto",
        "02": "Fundamental Incompleto",
        "03": "Fundamental Completo",
        "04": "Médio Incompleto",
        "05": "Médio Completo",
        "06": "Superior Incompleto",
        "07": "Superior Completo",
        "08": "Pós-graduação",
        "09": "Não informado"
    }
    df_inst = dados["instrucao"].copy()
    df_inst["grau_instrucao"] = df_inst["grau_instrucao"].astype(str).str.zfill(2)
    df_inst["instrucao_desc"] = df_inst["grau_instrucao"].map(mapa_instrucao).fillna(df_inst["grau_instrucao"])

    fig2 = px.bar(
        df_inst,
        x="instrucao_desc",
        y="total",
        title="Distribuição por Escolaridade",
        labels={"total": "Total", "instrucao_desc": "Nível de Instrução"}
    )
    fig2.update_xaxes(tickangle=45)
    st.plotly_chart(fig2, width="stretch")

with col2:
    st.subheader("Contratações por Faixa Etária")

    fig3 = px.pie(
        dados["faixa_etaria"],
        values="total",
        names="faixa_etaria",
        title="Distribuição Etária",
        hole=0.3,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(fig3, width="stretch")

# ============================================
# MAIS GRAFICOS
# ============================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Tipos de Movimentação")

    df_mov = dados["movimentacao"].copy()
    df_mov["tipo"] = df_mov["codigo"].astype(str).str.zfill(2).map({
        "01": "Admissão",
        "02": "Desligamento",
        "31": "Reintegração",
        "32": "Outros"
    }).fillna(df_mov["codigo"].astype(str))

    fig4 = px.bar(
        df_mov,
        x="tipo",
        y="total",
        title="Admissões e Desligamentos",
        labels={"total": "Total", "tipo": ""}
    )
    st.plotly_chart(fig4, width="stretch")

with col2:
    st.subheader("Tipos de Estabelecimento")

    df_est = dados["estabelecimento"].copy()
    df_est["tipo_desc"] = df_est["codigo"].astype(str).map({
        "1": "CNPJ",
        "01": "CNPJ",
        "3": "CEI",
        "03": "CEI"
    }).fillna("Outros")

    fig5 = px.bar(
        df_est,
        x="tipo_desc",
        y="total",
        title="Contratações por Tipo de Estabelecimento",
        labels={"total": "Total", "tipo_desc": ""}
    )
    st.plotly_chart(fig5, width="stretch")

# ============================================
# TABELA DE DADOS
# ============================================
st.markdown("---")
st.header("Dados Detalhados")

if st.checkbox("Mostrar dados brutos"):
    aba1, aba2, aba3, aba4, aba5 = st.tabs([
        "Evolução Anual", "Nível Instrução", "Faixa Etária",
        "Movimentação", "Estabelecimento"
    ])

    with aba1:
        st.dataframe(dados["evolucao"], width="stretch")
    with aba2:
        st.dataframe(dados["instrucao"], width="stretch")
    with aba3:
        st.dataframe(dados["faixa_etaria"], width="stretch")
    with aba4:
        st.dataframe(dados["movimentacao"], width="stretch")
    with aba5:
        st.dataframe(dados["estabelecimento"], width="stretch")

# ============================================
# RODAPE
# ============================================
st.markdown("---")
st.caption("Dashboard desenvolvido para Projeto Integrador - PUC Goiás")
st.caption(f"Dados processados em: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
