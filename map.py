import streamlit as st
import pandas as pd
import plotly.express as px

# --- Configuração da Página ---
# Define o título da página, o ícone e o layout para ocupar a largura inteira.
st.set_page_config(
    page_title="Destino das Exportações Brasileiras em 2024",
    page_icon="📊",
    layout="wide",
)
# --- Carregamento dos dados ---
df = pd.read_csv("data-4UBN9.csv")

# --- Análises Visuais com Plotly ---
st.subheader("Gráficos")

col_graf1 = st.columns(1)[0]
with col_graf1:
    if not df.empty:
        grafico_paises = px.choropleth(
        df,
        locations='País1',
        locationmode='country names',
        color='Valor - em US$',
        color_continuous_scale='rdylgn',
        title='Exportações por País em 2024',
        )    
        grafico_paises.update_layout(title_x=0.1)
        st.plotly_chart(grafico_paises, use_container_width=True)

    else:
        st.warning("Nenhum dado para exibir no mapa de países.")

# --- Tabela de Dados Detalhados ---
st.subheader("Dados Detalhados")
st.dataframe(df)