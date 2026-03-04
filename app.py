

import streamlit as st

st.set_page_config(page_title="Dashboard Superstore", page_icon="📊", layout="wide")

st.title("📊 Dashboard de Vinhos – Segmentação")
st.write("ashboard em construção — análise exploratória inicial. 🚀")

with st.sidebar:
    st.header("Filtros")
    st.write("Adiciona aqui os controlos quando tiveres os dados.")

col1, col2 = st.columns(2)
with col1:
    st.metric("Vendas Totais", "€ 98.000", "+3%")
with col2:
    st.metric("Clientes Ativos", "1.200", "-2%"")

st.line_chart({"Vendas": [200, 300, 250, 400, 380, 420]})

st.line_chart({"Lucro": [50, 80, 60, 100, 90, 110]})

with st.sidebar:
    st.header("Filtros")
    st.write("Adiciona aqui os controlos quando tiveres os dados.")

with st.sidebar:
    st.header("Filtros")
    ano = st.selectbox("Seleciona o ano:", [2022, 2023, 2024])
    preco = st.slider("Preço mínimo:", 0, 100, 20)

