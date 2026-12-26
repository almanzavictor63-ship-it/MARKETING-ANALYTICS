
import matplotlib.pyplot as plt
import numpy as np
import plotly.express as px
def graficos_roas(TIENDAS, VALORES):#CREAMOS LA FUNCION
        plt.figure(figsize=(10,9)) #CREAMOS EL ESPACIO DE LA FIGURA VISUAL
        plt.bar(TIENDAS, VALORES) #CREAMOS LAS BARRAS

        plt.title("COMPARATION OF ROAS BETWEEN CAMPAINGS")
        plt.xlabel("Campaigns")
        plt.ylabel("Values")

        plt.tight_layout()
        plt.show()


def graficos_comparacion (CAMPANA, REVENUE, GASTO_PUBLICITARIO):
        #DATOS
        categorias = CAMPANA
        Ganancias = REVENUE
        Gasto_Publicitario = GASTO_PUBLICITARIO

        #ANCHO DE BARRA
        x = np.arange(len(categorias))
        ancho = 0.15 #Measuring the width of the bar

        #LIENZO Y BARRAS
        plt.figure(figsize=(10,9))#The size
        plt.bar(x - ancho/2, Ganancias, width = ancho, label="Ganancias Netas") #First bar
        plt.bar(x + ancho/2, Gasto_Publicitario, width = ancho, label = "Gasto Publicitario") #Second bar
        #ETIQUETA LEYENDAS  YTITULO
        plt.xticks(x, categorias) #Names of bars
        plt.title("Comparacion de Revenue, Gasto Publicitario")
        plt.xlabel("Categoria")
        plt.ylabel("Monto")
        plt.legend()

        plt.tight_layout()
        plt.show()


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
