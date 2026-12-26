import streamlit as st 
from data_loader import load_data
from metrics import add_all_metrics
from charts import graficos_vivos_roas, grafico_vivo_comparacion

st.set_page_config(page_title = "Dashboard de Marketing", layout = "wide")
st.title("Dashboard de Campañas de Marketing")

DATOS = r"campanas_marketing.xlsx"
hojas = load_data(DATOS)
hojas = add_all_metrics(hojas)

#Mostrar la tabla interactiva
st.subheader("Tabla de excel de marketing")
st.dataframe(hojas)

#Filtro
st.sidebar.header("Filtros")
marcas = hojas["campana"].unique()
selecciones = st.sidebar.multiselect(
    label="Seleccione",
    options=marcas,
    default=marcas
)
df_filtrado = hojas[hojas["campana"].isin(selecciones)]

revenue_total = df_filtrado["revenue"].sum()
gasto_total = df_filtrado["gasto_publicitario"].sum()
resultado_total = df_filtrado["Resultados_Publicitarios"].sum()
roas_promedio = df_filtrado["roas"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label = "Revenue Total", value = f"S/{revenue_total:,.0f}")
with col2:
    st.metric(label="Gasto Total", value = f"S/{gasto_total:,.0f}")
with col3:
    st.metric(label="Resultado Total", value = f"S/{resultado_total:,.0f}")
with col4:
    st.metric(label = "ROAS promedio", value = f"{roas_promedio:,.2f}x")

#Mostrar tus graficos de Plotly
col1, col2 = st.columns(2)
with col1:
    st.subheader("ROAS por campaña")
    fig_roas = graficos_vivos_roas(df_filtrado, "campana" ,"roas")
    st.plotly_chart(fig_roas, use_container_width=True)
with col2:
    st.subheader("Comparacion de Ingresos y gastos publicitarios por campaña")
    fig_comp = grafico_vivo_comparacion(
                df_filtrado, 
                "campana", 
                ["revenue", "gasto_publicitario"], 
                "Comparacion de Ingresos y Gastos publicitarios por campaña"
    )
    st.plotly_chart(fig_comp, use_container_width=True)

