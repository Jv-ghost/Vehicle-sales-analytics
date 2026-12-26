# Importação das bibliotecas
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Vehicle Sales Analytics",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Definição do caminho do arquivo
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "vehicles_clean.csv"


# Carregamento dos dados
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["date_posted"])


df = load_data()

# ==========================================
# FILTROS INTERATIVOS
# ==========================================

st.sidebar.header("🔎 Filtros")

selected_types = st.sidebar.multiselect(
    "Categoria do veículo",
    options=sorted(df["type"].dropna().unique()),
    placeholder="Todas as categorias",
)

selected_conditions = st.sidebar.multiselect(
    "Estado de conservação",
    options=sorted(df["condition"].dropna().unique()),
    placeholder="Todas as condições",
)

selected_fuels = st.sidebar.multiselect(
    "Tipo de combustível",
    options=sorted(df["fuel"].dropna().unique()),
    placeholder="Todos os combustíveis",
)

selected_transmissions = st.sidebar.multiselect(
    "Transmissão",
    options=sorted(df["transmission"].dropna().unique()),
    placeholder="Todas as transmissões",
)

# Limites do ano-modelo
min_year = int(df["model_year"].min())
max_year = int(df["model_year"].max())

selected_years = st.sidebar.slider(
    "Ano-modelo", min_value=min_year, max_value=max_year, value=(min_year, max_year)
)

# Filtro de preço opcional
filter_price = st.sidebar.checkbox("Filtrar por faixa de preço")

if filter_price:
    min_price = int(df["price"].min())
    max_price = int(df["price"].max())

    selected_prices = st.sidebar.slider(
        "Faixa de preço (USD)",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price),
    )

# ==========================================
# APLICAÇÃO DOS FILTROS
# ==========================================

df_filtered = df.copy()

if selected_types:
    df_filtered = df_filtered[df_filtered["type"].isin(selected_types)]

if selected_conditions:
    df_filtered = df_filtered[df_filtered["condition"].isin(selected_conditions)]

if selected_fuels:
    df_filtered = df_filtered[df_filtered["fuel"].isin(selected_fuels)]

if selected_transmissions:
    df_filtered = df_filtered[df_filtered["transmission"].isin(selected_transmissions)]

# Filtrando o ano-modelo
df_filtered = df_filtered[
    df_filtered["model_year"].between(selected_years[0], selected_years[1])
]

# Aplicando o filtro de preço somente quando ativado
if filter_price:
    df_filtered = df_filtered[
        df_filtered["price"].between(selected_prices[0], selected_prices[1])
    ]

st.sidebar.divider()

st.sidebar.write(f"Anúncios encontrados: {len(df_filtered):,}")


# Cabeçalho inicial
st.title("🚗 Vehicle Sales Analytics")

st.markdown("Dashboard interativo para análise de anúncios de veículos.")

st.divider()


def format_number(value, decimals=0, prefix="", suffix=""):

    if pd.isna(value):
        return "N/D"

    formatted = f"{value:,.{decimals}f}"

    formatted = formatted.replace(",", "#").replace(".", ",").replace("#", ".")

    return f"{prefix}{formatted}{suffix}"


# ==========================================
# INDICADORES DE DESEMPENHO (KPIs)
# ==========================================

st.header("Visão geral do mercado")

if df_filtered.empty:
    st.warning("Nenhum veículo encontrado com os filtros selecionados.")
    st.stop()

# Calculando os indicadores
total_vehicles = len(df_filtered)
average_price = df_filtered["price"].mean()
median_price = df_filtered["price"].median()
average_odometer = df_filtered["odometer"].mean()
average_days = df_filtered["days_listed"].mean()

# Criando as colunas
col1, col2, col3, col4, col5 = st.columns(5)

# Exibindo os indicadores
col1.metric(label="Total de anúncios", value=format_number(total_vehicles))

col2.metric(label="Preço médio", value=format_number(average_price, 2, prefix="US$ "))

col3.metric(label="Preço mediano", value=format_number(median_price, 2, prefix="US$ "))

col4.metric(label="Odômetro médio", value=format_number(average_odometer))

col5.metric(
    label="Tempo médio anunciado", value=format_number(average_days, 1, suffix=" dias")
)

st.divider()

# ==========================================
# ANÁLISE EXPLORATÓRIA
# ==========================================

st.header("Análise exploratória")

st.caption(
    "Explore a distribuição dos dados e a relação "
    "entre as características dos veículos."
)

limit_outliers = st.checkbox("Limitar a escala visual ao percentil 99", value=True)

col_hist, col_scatter = st.columns(2)

# ==========================================
# HISTOGRAMA DE ODÔMETRO
# ==========================================

with col_hist:

    st.subheader("Distribuição do odômetro")

    show_histogram = st.checkbox("Exibir histograma", value=True, key="show_histogram")

    if show_histogram:

        histogram_data = df_filtered.dropna(subset=["odometer"])

        if histogram_data.empty:

            st.info("Não há dados suficientes para esta análise.")

        else:

            fig_hist = px.histogram(
                histogram_data,
                x="odometer",
                nbins=60,
                labels={"odometer": "Odômetro"},
                color_discrete_sequence=["#2563EB"],
                template="plotly_dark",
            )

            fig_hist.update_layout(
                yaxis_title="Quantidade de anúncios",
                bargap=0.05,
                height=450,
                paper_bgcolor="#0E1117",
                plot_bgcolor="#0E1117",
            )

            if limit_outliers:

                fig_hist.update_xaxes(
                    range=[0, histogram_data["odometer"].quantile(0.99)]
                )

            fig_hist.update_xaxes(tickformat=",.0f")

            st.plotly_chart(fig_hist, use_container_width=True, theme=None)

# ==========================================
# DISPERSÃO DE PREÇO E ODÔMETRO
# ==========================================

with col_scatter:

    st.subheader("Preço × Odômetro")

    show_scatter = st.checkbox(
        "Exibir gráfico de dispersão", value=True, key="show_scatter"
    )

    if show_scatter:

        scatter_data = df_filtered.dropna(subset=["price", "odometer"])

        if scatter_data.empty:

            st.info("Não há dados suficientes para esta análise.")

        else:

            fig_scatter = px.scatter(
                scatter_data,
                x="odometer",
                y="price",
                color="condition",
                hover_data=["model", "model_year", "type"],
                labels={
                    "odometer": "Odômetro",
                    "price": "Preço (USD)",
                    "condition": "Condição",
                    "model": "Modelo",
                    "model_year": "Ano-modelo",
                    "type": "Categoria",
                },
                opacity=0.5,
                template="plotly_dark",
            )

            fig_scatter.update_traces(marker={"size": 4})

            fig_scatter.update_layout(
                height=450, paper_bgcolor="#0E1117", plot_bgcolor="#0E1117"
            )

            if limit_outliers:

                fig_scatter.update_xaxes(
                    range=[0, scatter_data["odometer"].quantile(0.99)]
                )

                fig_scatter.update_yaxes(
                    range=[0, scatter_data["price"].quantile(0.99)]
                )

            fig_scatter.update_xaxes(tickformat=",.0f")
            fig_scatter.update_yaxes(tickformat=",.0f")

            st.plotly_chart(fig_scatter, use_container_width=True, theme=None)

st.divider()

# ==========================================
# ANÁLISE DE MERCADO
# ==========================================

st.header("Análise de mercado")

col_price, col_type = st.columns(2)

# ==========================================
# HISTOGRAMA DE PREÇOS
# ==========================================

with col_price:

    st.subheader("Distribuição dos preços")

    price_data = df_filtered.dropna(subset=["price"])

    if price_data.empty:

        st.info("Não há preços disponíveis para esta análise.")

    else:

        fig_price = px.histogram(
            price_data,
            x="price",
            nbins=100,
            labels={"price": "Preço (USD)"},
            color_discrete_sequence=["#2563EB"],
            template="plotly_dark",
        )

        fig_price.update_layout(
            yaxis_title="Quantidade de anúncios",
            bargap=0.05,
            height=450,
            paper_bgcolor="#0E1117",
            plot_bgcolor="#0E1117",
        )

        if limit_outliers:

            fig_price.update_xaxes(range=[0, price_data["price"].quantile(0.99)])

        fig_price.update_xaxes(tickformat=",.0f")

        st.plotly_chart(fig_price, use_container_width=True, theme=None)

# ==========================================
# ANÚNCIOS POR CATEGORIA
# ==========================================

with col_type:

    st.subheader("Anúncios por categoria")

    vehicles_by_type = (
        df_filtered["type"]
        .value_counts()
        .rename_axis("type")
        .reset_index(name="quantity")
    )

    vehicles_by_type["percentage"] = (
        vehicles_by_type["quantity"] / len(df_filtered) * 100
    ).round(2)

    fig_type = px.bar(
        vehicles_by_type,
        x="quantity",
        y="type",
        orientation="h",
        text="quantity",
        hover_data=["percentage"],
        labels={
            "type": "Categoria",
            "quantity": "Quantidade de anúncios",
            "percentage": "Percentual (%)",
        },
        color_discrete_sequence=["#2563EB"],
        template="plotly_dark",
    )

    fig_type.update_layout(
        yaxis={"categoryorder": "total ascending"},
        height=450,
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
    )

    fig_type.update_traces(textposition="outside", cliponaxis=False)

    fig_type.update_xaxes(tickformat=",.0f")

    st.plotly_chart(fig_type, use_container_width=True, theme=None)

# ==========================================
# PREÇOS POR CONDIÇÃO
# ==========================================

st.subheader("Distribuição dos preços por condição")

condition_order = ["salvage", "fair", "good", "excellent", "like new", "new"]

condition_data = df_filtered.dropna(subset=["price"])

if condition_data.empty:

    st.info("Não há preços disponíveis para esta análise.")

else:

    fig_condition = px.box(
        condition_data,
        x="condition",
        y="price",
        color="condition",
        category_orders={"condition": condition_order},
        labels={"condition": "Estado de conservação", "price": "Preço (USD)"},
        template="plotly_dark",
    )

    fig_condition.update_layout(
        showlegend=False, height=450, paper_bgcolor="#0E1117", plot_bgcolor="#0E1117"
    )

    if limit_outliers:

        fig_condition.update_yaxes(range=[0, condition_data["price"].quantile(0.99)])

    fig_condition.update_yaxes(tickformat=",.0f")

    st.plotly_chart(fig_condition, use_container_width=True, theme=None)

st.divider()

# ==========================================
# TABELA INTERATIVA DE VEÍCULOS
# ==========================================

st.header("Detalhamento dos veículos")

st.write("Consulte os anúncios de veículos de acordo " "com os filtros selecionados.")

# Quantidade de registros exibidos
rows_to_display = st.selectbox(
    "Quantidade de registros para exibição",
    options=[10, 25, 50, 100, 500, 1000],
    index=2,
)

# Criando uma cópia para apresentação
df_display = df_filtered.copy()

# Formatando a data de publicação
df_display["date_posted"] = df_display["date_posted"].dt.strftime("%d/%m/%Y")

# Traduzindo a informação de tração
df_display["is_4wd"] = df_display["is_4wd"].map({1: "Sim", 0: "Não informado"})

# Renomeando as colunas para apresentação
df_display = df_display.rename(
    columns={
        "price": "Preço (USD)",
        "model_year": "Ano-modelo",
        "model": "Modelo",
        "condition": "Condição",
        "cylinders": "Cilindros",
        "fuel": "Combustível",
        "odometer": "Odômetro",
        "transmission": "Transmissão",
        "type": "Categoria",
        "paint_color": "Cor",
        "is_4wd": "Tração 4x4",
        "date_posted": "Data do anúncio",
        "days_listed": "Dias anunciado",
    }
)

# Exibindo a tabela
st.dataframe(
    df_display.head(rows_to_display),
    use_container_width=True,
    hide_index=True,
    height=400,
)

st.caption(
    f"Exibindo {min(rows_to_display, len(df_filtered)):,} "
    f"de {len(df_filtered):,} anúncios encontrados."
)

# ==========================================
# EXPORTAÇÃO DOS DADOS
# ==========================================

st.subheader("Exportação dos dados")

csv_filtered = df_filtered.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="📥 Baixar dados filtrados (CSV)",
    data=csv_filtered,
    file_name="vehicles_filtered.csv",
    mime="text/csv",
)

st.caption(
    "O arquivo contém todos os registros correspondentes "
    "aos filtros selecionados, independentemente da "
    "quantidade exibida na tabela."
)

st.divider()

# ==========================================
# RODAPÉ
# ==========================================

st.caption(
    "Vehicle Sales Analytics | " "Desenvolvido com Python, Pandas, Plotly e Streamlit."
)

st.caption("Desenvolvido por João Vitor.")

st.caption(
    "Os dados representam anúncios, não vendas realizadas. "
    "Alguns anos-modelo e números de cilindros são "
    "estimativas estatísticas resultantes do tratamento."
)
