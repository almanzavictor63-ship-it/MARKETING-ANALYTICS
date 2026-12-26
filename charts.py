import plotly.express as px

def graficos_vivos_roas(df,CAMPANA, ROAS):
        fig = px.bar(
                df,
                x = CAMPANA,
                y = ROAS,
                barmode = "group",
                title = "Comparacion de ROAS de las campañas"
        )
        return fig


def grafico_vivo_comparacion(df,CAMPANA, REVENUE, titulo):
        fig = px.bar(
                df,
                x=CAMPANA,
                y = REVENUE,
                barmode = "group",
                title = titulo
        )
        return fig
