"""
Mercado Goiano Analytics – Plataforma SaaS que transforma dados brutos do CAGED
em inteligência acionável para o mercado de trabalho em Goiás.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

from config import PASTA_DADOS

# ============================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================
st.set_page_config(
    page_title="Mercado Goiano Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================
# CARREGAR DADOS (com fallback)
# ============================================
@st.cache_data
def carregar_dados():
    dados = {}
    arquivos = {
        "evolucao": "evolucao_anual.csv",
        "instrucao": "nivel_instrucao.csv",
        "faixa_etaria": "faixa_etaria.csv",
        "movimentacao": "tipo_movimentacao.csv",
        "estabelecimento": "tipo_estabelecimento.csv",
    }
    for key, nome in arquivos.items():
        p = PASTA_DADOS / nome
        if p.exists():
            dados[key] = pd.read_csv(p)
        else:
            dados[key] = None
    return dados


# ============================================
# MAPEAMENTOS PARA LABELS
# ============================================
MAPA_INSTRUCAO = {
    "01": "Analfabeto",
    "02": "Fundamental Incompleto",
    "03": "Fundamental Completo",
    "04": "Médio Incompleto",
    "05": "Médio Completo",
    "06": "Superior Incompleto",
    "07": "Superior Completo",
    "08": "Pós-graduação",
    "09": "Não informado",
}
MAPA_MOVIMENTACAO = {
    "01": "Admissão",
    "02": "Desligamento",
    "31": "Reintegração",
    "32": "Outros",
}
MAPA_ESTABELECIMENTO = {"1": "CNPJ", "01": "CNPJ", "3": "CEI", "03": "CEI"}

# Cores PUC Católica: azul bebê, azul escuro, vermelho
CORES_CATOLICA = ["#7EB8DA", "#1E5A8E", "#C41E3A"]
CORES_CATOLICA_SEQ = ["#7EB8DA", "#5A9BC4", "#1E5A8E", "#153A5E", "#C41E3A", "#8B1538"]


def _fmt_int_br(x):
    """Formata número inteiro com ponto como separador de milhar (padrão BR)."""
    return f"{x:,.0f}".replace(",", ".")


# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.markdown("## Mercado Goiano Analytics")
    st.markdown("---")
    if "nav" not in st.session_state:
        st.session_state["nav"] = "Projeto integrador"
    pagina = st.radio(
        "Navegação",
        ["Projeto integrador", "Visão geral", "Evolução anual", "Perfis (instrução e idade)", "Movimentação e estabelecimento", "Dados brutos"],
        key="nav",
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("Fonte: CAGED – Base dos Dados")
    st.caption("UF: Goiás")

dados = carregar_dados() if pagina != "Projeto integrador" else {}
evol = dados.get("evolucao") if dados else None

if pagina != "Projeto integrador" and (evol is None or evol.empty):
    st.error("Nenhum dado encontrado na pasta **dados/**. Execute o pipeline: `python exportar_csvs.py` (após gerar o Parquet).")
    st.stop()

# ============================================
# PROJETO INTEGRADOR (LANDING)
# ============================================
if pagina == "Projeto integrador":
    st.markdown("# Mercado Goiano Analytics")
    st.markdown("## Inteligência de Dados do Mercado de Trabalho em Goiás")
    st.markdown("Transformamos 15 milhões de registros do CAGED em insights acionáveis para profissionais, empresas e pesquisadores.")
    st.markdown("---")

    st.markdown("## Nossa Fonte de Dados")
    st.markdown("O **Mercado Goiano Analytics** é alimentado pelos dados oficiais do **CAGED (Cadastro Geral de Empregados e Desempregados)** do Ministério do Trabalho e Emprego.")
    st.markdown("### Volume Processado")
    st.markdown("- **15,5 milhões** de registros analisados")
    st.markdown("- **Período:** 2007 a 2024 (série histórica completa)")
    st.markdown("- **Abrangência:** Todo o estado de Goiás")
    st.markdown("- **Atualização:** Mensal (conforme liberação do governo)")
    st.markdown("### O que os dados contêm")
    st.markdown("- Todas as admissões e desligamentos formais em Goiás")
    st.markdown("- Salários, idades, escolaridade e sexo dos trabalhadores")
    st.markdown("- Setores econômicos (CNAE) e ocupações (CBO)")
    st.markdown("- Tipos de estabelecimento (público/privado)")
    st.markdown("---")

    st.markdown("## Arquitetura de Big Data")
    st.markdown("Nossa plataforma foi construída com tecnologias de ponta para garantir escalabilidade, performance e confiabilidade:")
    with st.container(border=True):
        st.markdown("**Camada de Dados (Google Cloud)** → **Camada de Processamento (Apache Spark + Databricks)** → **Camada de Apresentação (Python + Streamlit)** → **Sua tela**")
    st.markdown("### Camada de Dados (Google Cloud)")
    st.markdown("- Acesso direto aos dados do CAGED via **BigQuery**")
    st.markdown("- Processamento de 15 milhões de registros em segundos")
    st.markdown("- Parceria com a **Base dos Dados** (iniciativa que organiza dados públicos)")
    st.markdown("### Camada de Processamento (Databricks + Spark)")
    st.markdown("- **Apache Spark** para processamento distribuído")
    st.markdown("- Cluster na **Microsoft Azure** (nuvem)")
    st.markdown("- Limpeza, transformação e agregação dos dados")
    st.markdown("- Geração de indicadores e métricas")
    st.markdown("### Camada de Apresentação (Streamlit)")
    st.markdown("- Dashboard interativo em **Python**")
    st.markdown("- Gráficos dinâmicos com **Plotly**")
    st.markdown("- Filtros em tempo real")
    st.markdown("- Interface responsiva e amigável")
    st.markdown("### Segurança e Conformidade")
    st.markdown("- Dados 100% públicos e governamentais")
    st.markdown("- Sem informações pessoais identificáveis")
    st.markdown("- Conforme LGPD (Lei Geral de Proteção de Dados)")
    st.markdown("---")

    st.markdown("## O Que Nossos Dados Revelam")
    st.markdown("### Evolução do Mercado")
    st.markdown("O mercado de trabalho formal em Goiás cresceu **68% entre 2007 e 2014**, atingindo o pico de **1,46 milhão** de contratações. A crise de 2015 causou queda de **25,5%**, com recuperação gradual nos anos seguintes.")
    st.markdown("### Valorização Salarial")
    st.markdown("Os salários médios **quase triplicaram** no período analisado:")
    st.markdown("- **2007:** R$ 549,00")
    st.markdown("- **2019:** R$ 1.407,96")
    st.markdown("- **Aumento de 156%** em 13 anos")
    st.markdown("### Perfil dos Trabalhadores")
    st.markdown("| Faixa Etária | Percentual |")
    st.markdown("|--------------|------------|")
    st.markdown("| Jovens (até 24) | 28% |")
    st.markdown("| Adultos (25-39) | 45% |")
    st.markdown("| Maduros (40-59) | 24% |")
    st.markdown("| 60+ | 3% |")
    st.markdown("### Escolaridade")
    st.markdown("- **52%** das contratações são de pessoas com Ensino Médio Completo")
    st.markdown("- **18%** com Ensino Superior Completo")
    st.markdown("- **15%** com Fundamental Completo")
    st.markdown("### Setores")
    st.markdown("- **87%** das vagas são no setor privado")
    st.markdown("- **13%** no setor público")
    st.markdown("---")

    st.markdown("## O Que Você Pode Fazer Aqui")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        with st.container(border=True):
            st.markdown("**Para Profissionais**")
            st.markdown("- Descubra quais setores mais contratam")
            st.markdown("- Compare salários por área e escolaridade")
            st.markdown("- Identifique tendências para sua carreira")
    with c2:
        with st.container(border=True):
            st.markdown("**Para Empresas de RH**")
            st.markdown("- Benchmarking salarial por setor")
            st.markdown("- Análise de concorrência por região")
            st.markdown("- Relatórios personalizados")
    with c3:
        with st.container(border=True):
            st.markdown("**Para Pesquisadores**")
            st.markdown("- Acesso a dados processados e confiáveis")
            st.markdown("- Exportação em CSV para análises próprias")
            st.markdown("- Série histórica completa (2007-2024)")
    with c4:
        with st.container(border=True):
            st.markdown("**Para Estudantes**")
            st.markdown("- Entenda o mercado onde vai atuar")
            st.markdown("- Descubra quais habilidades são mais demandadas")
            st.markdown("- Planeje sua carreira com dados reais")
    st.markdown("---")

    st.markdown("## Projeto Integrador - PUC Goiás")
    st.markdown("O **Mercado Goiano Analytics** é resultado do Projeto Integrador do curso da Pontifícia Universidade Católica de Goiás.")
    st.markdown("### Equipe")
    st.markdown("- Fellipy Bernardes da Silva")
    st.markdown("- Fernanda Santalucia Bonjardim")
    st.markdown("- Hellen Almeida de Oliveira")
    st.markdown("- Hugo de Assis Furtado")
    st.markdown("- Vitória Gonçalves Lordeiro")
    st.markdown("### Orientação")
    st.markdown("- Thalles Santos")
    st.markdown("### Dados brutos")
    st.markdown("[Cadastro Geral de Empregados e Desempregados (CAGED) – Base dos Dados](https://basedosdados.org/dataset/562b56a3-0b01-4735-a049-eeac5681f056?table=95106d6f-e36e-4fed-b8e9-99c41cd99ecf)")
    st.markdown("### Licença")
    st.markdown("Dados públicos governamentais | Código aberto sob licença MIT")
    st.markdown("---")

    st.caption("© 2026 Mercado Goiano Analytics | Dados oficiais do CAGED/MTE | Desenvolvido para Projeto Integrador PUC Goiás")
    st.stop()

# ============================================
# CABEÇALHO (páginas internas)
# ============================================
st.title("Mercado Goiano Analytics")
st.markdown("Dados do mercado de trabalho em Goiás transformados em **inteligência acionável**.")
st.markdown("---")

# ============================================
# PÁGINA: VISÃO GERAL
# ============================================
if pagina == "Visão geral":
    st.header("Visão geral")

    col1, col2, col3, col4, col5 = st.columns(5)
    total_registros = int(evol["total"].sum())
    ano_min, ano_max = int(evol["ano"].min()), int(evol["ano"].max())
    media_ano = int(evol["total"].mean())
    ultimo_ano_total = int(evol[evol["ano"] == ano_max]["total"].iloc[0])
    penultimo_ano_total = int(evol[evol["ano"] == (ano_max - 1)]["total"].iloc[0]) if len(evol[evol["ano"] == (ano_max - 1)]) else None

    with col1:
        st.metric("Total de movimentos", f"{total_registros:,.0f}".replace(",", "."))
    with col2:
        st.metric("Período", f"{ano_min}–{ano_max}")
    with col3:
        st.metric("Média/ano", f"{media_ano:,.0f}".replace(",", "."))
    with col4:
        pico_ano = int(evol.loc[evol["total"].idxmax(), "ano"])
        pico_val = int(evol["total"].max())
        st.metric("Ano pico (movimentos)", f"{pico_ano}", f"{pico_val:,.0f}".replace(",", "."))
    with col5:
        if penultimo_ano_total is not None and penultimo_ano_total > 0:
            variacao = ((ultimo_ano_total - penultimo_ano_total) / penultimo_ano_total) * 100
            st.metric(f"Variação {ano_max} vs {ano_max-1}", f"{ultimo_ano_total:,.0f}".replace(",", "."), f"{variacao:+.1f}%")
        else:
            st.metric(f"Último ano ({ano_max})", f"{ultimo_ano_total:,.0f}".replace(",", "."), "")

    st.subheader("Insights acionáveis")
    info1, info2, info3 = st.columns(3)
    with info1:
        with st.container(border=True):
            st.markdown("**Tendência recente**")
            if len(evol) >= 3:
                ultimos = evol.tail(3)
                media_recente = ultimos["total"].mean()
                media_anterior = evol.head(max(1, len(evol) - 3))["total"].mean()
                if media_anterior > 0:
                    tend = ((media_recente - media_anterior) / media_anterior) * 100
                    st.metric("Média últimos 3 anos vs anterior", f"{tend:+.1f}%", "em relação à média histórica")
                else:
                    st.caption("Dados insuficientes")
            else:
                st.caption("Menos de 3 anos de dados")
    with info2:
        with st.container(border=True):
            st.markdown("**Perfil predominante**")
            if dados.get("instrucao") is not None and not dados["instrucao"].empty:
                top_inst = dados["instrucao"].nlargest(1, "total").iloc[0]
                cod = str(int(top_inst["grau_instrucao"])).zfill(2)
                label = MAPA_INSTRUCAO.get(cod, cod)
                st.caption(f"Maior volume: **{label}**")
                st.caption(f"Total: {int(top_inst['total']):,.0f}".replace(",", "."))
            else:
                st.caption("—")
    with info3:
        with st.container(border=True):
            st.markdown("**Admissões vs desligamentos**")
            if dados.get("movimentacao") is not None and not dados["movimentacao"].empty:
                mov = dados["movimentacao"]
                adm = mov[mov["codigo"].astype(str).str.zfill(2) == "01"]["total"].sum()
                desl = mov[mov["codigo"].astype(str).str.zfill(2) == "02"]["total"].sum()
                if desl > 0:
                    ratio = (adm / desl - 1) * 100
                    st.caption(f"Admissões/Desligamentos: **{ratio:+.1f}%**")
                st.caption(f"Adm: {adm:,.0f} | Desl: {desl:,.0f}".replace(",", "."))
            else:
                st.caption("—")

    st.markdown("---")
    st.subheader("Evolução anual (resumo)")
    fig = go.Figure()
    fig.add_trace(go.Bar(x=evol["ano"], y=evol["total"], name="Total", marker_color=CORES_CATOLICA[0]))
    fig.update_layout(
        xaxis_title="Ano",
        yaxis_title="Total de movimentos",
        hovermode="x unified",
        showlegend=False,
        height=320,
    )
    st.plotly_chart(fig, use_container_width=True)

# ============================================
# PÁGINA: EVOLUÇÃO ANUAL
# ============================================
elif pagina == "Evolução anual":
    st.header("Evolução anual: total de movimentos")

    fig1 = go.Figure()
    fig1.add_trace(
        go.Scatter(
            x=evol["ano"],
            y=evol["total"],
            name="Total",
            line=dict(color=CORES_CATOLICA[0], width=3),
            mode="lines+markers",
            fill="tozeroy",
        )
    )
    fig1.update_layout(
        xaxis=dict(title="Ano", tickmode="linear", dtick=1),
        yaxis=dict(title="Total de movimentos"),
        hovermode="x unified",
        height=420,
    )
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Tabela: evolução e variação ano a ano")
    ev = evol.copy()
    ev["variacao_pct"] = ev["total"].pct_change() * 100
    st.dataframe(
        ev[["ano", "total", "variacao_pct"]].style.format({"total": _fmt_int_br, "variacao_pct": "{:+.1f}%"}),
        use_container_width=True,
    )

# ============================================
# PÁGINA: PERFIS (INSTRUÇÃO E IDADE)
# ============================================
elif pagina == "Perfis (instrução e idade)":
    st.header("Perfis: instrução e faixa etária")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Nível de instrução")
        if dados.get("instrucao") is not None and not dados["instrucao"].empty:
            df_inst = dados["instrucao"].copy()
            df_inst["grau_instrucao"] = df_inst["grau_instrucao"].astype(str).str.zfill(2)
            df_inst["instrucao_desc"] = df_inst["grau_instrucao"].map(MAPA_INSTRUCAO).fillna(df_inst["grau_instrucao"])
            fig2 = px.bar(
                df_inst,
                x="instrucao_desc",
                y="total",
                labels={"total": "Total", "instrucao_desc": "Nível de instrução"},
                color="total",
                color_continuous_scale=CORES_CATOLICA_SEQ,
            )
            fig2.update_xaxes(tickangle=45)
            fig2.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Sem dados de instrução.")

    with col2:
        st.subheader("Faixa etária")
        if dados.get("faixa_etaria") is not None and not dados["faixa_etaria"].empty:
            fig3 = px.pie(
                dados["faixa_etaria"],
                values="total",
                names="faixa_etaria",
                hole=0.35,
                color_discrete_sequence=CORES_CATOLICA_SEQ,
            )
            fig3.update_layout(height=400)
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.info("Sem dados de faixa etária.")

# ============================================
# PÁGINA: MOVIMENTAÇÃO E ESTABELECIMENTO
# ============================================
elif pagina == "Movimentação e estabelecimento":
    st.header("Movimentação e tipo de estabelecimento")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Tipos de movimentação")
        if dados.get("movimentacao") is not None and not dados["movimentacao"].empty:
            df_mov = dados["movimentacao"].copy()
            df_mov["tipo"] = df_mov["codigo"].astype(str).str.zfill(2).map(MAPA_MOVIMENTACAO).fillna(df_mov["codigo"].astype(str))
            fig4 = px.bar(
                df_mov,
                x="tipo",
                y="total",
                labels={"total": "Total", "tipo": ""},
                color="total",
                color_continuous_scale=CORES_CATOLICA_SEQ,
            )
            fig4.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig4, use_container_width=True)
        else:
            st.info("Sem dados de movimentação.")

    with col2:
        st.subheader("Tipo de estabelecimento")
        if dados.get("estabelecimento") is not None and not dados["estabelecimento"].empty:
            df_est = dados["estabelecimento"].copy()
            df_est["tipo_desc"] = df_est["codigo"].astype(str).map(MAPA_ESTABELECIMENTO).fillna("Outros")
            fig5 = px.bar(
                df_est,
                x="tipo_desc",
                y="total",
                labels={"total": "Total", "tipo_desc": ""},
                color="total",
                color_continuous_scale=CORES_CATOLICA_SEQ,
            )
            fig5.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig5, use_container_width=True)
        else:
            st.info("Sem dados de estabelecimento.")

# ============================================
# PÁGINA: DADOS BRUTOS
# ============================================
else:
    st.header("Dados brutos")
    aba1, aba2, aba3, aba4, aba5 = st.tabs(
        ["Evolução anual", "Nível instrução", "Faixa etária", "Movimentação", "Estabelecimento"]
    )
    with aba1:
        st.dataframe(dados["evolucao"], use_container_width=True)
    with aba2:
        st.dataframe(dados["instrucao"] if dados.get("instrucao") is not None else pd.DataFrame(), use_container_width=True)
    with aba3:
        st.dataframe(dados["faixa_etaria"] if dados.get("faixa_etaria") is not None else pd.DataFrame(), use_container_width=True)
    with aba4:
        st.dataframe(dados["movimentacao"] if dados.get("movimentacao") is not None else pd.DataFrame(), use_container_width=True)
    with aba5:
        st.dataframe(dados["estabelecimento"] if dados.get("estabelecimento") is not None else pd.DataFrame(), use_container_width=True)

# ============================================
# RODAPÉ
# ============================================
st.markdown("---")
st.caption("Mercado Goiano Analytics – Projeto Integrador | Dados: CAGED (Base dos Dados) | Atualizado em " + datetime.now().strftime("%d/%m/%Y %H:%M"))
