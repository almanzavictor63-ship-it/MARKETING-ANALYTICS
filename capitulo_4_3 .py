#THERE ARE DIFFERENTES CAMPAINGS WITH DIFFERENTES BUDGETS OR INDICATES TO ALLOCATE
#THIS SOFTWARE HAS THE OBJETIVE TO GENERATE REPORTS TO DIFFERENTS CAMPAINGS 
#IMPORT LIBRARIES
from IPython.display import display
import pandas as pd
import openpyxl
import matplotlib.pyplot as plt
import numpy as np
import plotly.express as px
#IMPORTAMOS EL  EXCEL
DATOS = r"C:\Users\Usuario\Desktop\PRACTICE\CAPITULO 4\campanas_marketing.xlsx"
#OPEN EXCEL 
#DATA VALIDATION
ABRIR = pd.ExcelFile(DATOS)#abre el excel
HOJAS = pd.read_excel(DATOS)#READ EXCEL
print(HOJAS)#SEE EXCEL
#IDENTIFY ROWS AND COLUMNS 
print(len(HOJAS.axes[0]))
print(len(HOJAS.axes[1]))
#IDENTIFY MISSING VALUES 
print(HOJAS.isna().all(axis=0))
print(HOJAS.isna().any(axis=0))
print(HOJAS.isna().all(axis=1))
print(HOJAS.isna().any(axis=1))
print(HOJAS.isna().sum(axis=0))
print(HOJAS.isna().sum(axis=1))


 #VERIFY DATA TYPES
print(HOJAS.dtypes)
#IDENTIFY DUPLICATED RECORDS
print(HOJAS.duplicated())
print(HOJAS.duplicated().sum())
#SHOW DUPLICATED ROWS
print(HOJAS[HOJAS.duplicated(keep=False)])
#IDENTIFY REPETITIVE CAMPAINGS NAME
print(HOJAS.duplicated(subset=["impresiones"]))
#SEMANTIC VALIDATION
print((HOJAS["impresiones"] < 0).any())
print((HOJAS["gasto_publicitario"] < 0).any())

#BUSINESS LOGIC
    # Calculate CTR

def safe_divisiones(numerador, denominador):
        Denominador_seguro = denominador.mask(denominador<=0, pd.NA)
        resultado = numerador/Denominador_seguro
        return resultado
def safe_multiplication(numerador, denominador):
        Denominador_seguro = denominador.mask(denominador<0, pd.NA)
        resultado = numerador*Denominador_seguro
        return resultado
def safe_rest(numerador, denominador):
        Denominador_seguro = denominador.mask(denominador<0, pd.NA)
        resultado = numerador-Denominador_seguro
        return resultado

def CTR (Click, Impresiones):
        #What if there arent any value
        ctr = safe_divisiones(Click, Impresiones)*100
        return ctr
HOJAS["ctr"] = CTR(HOJAS["clics"],HOJAS["impresiones"])

    # Calculate Conversion Rate

def conversion_rate (Conversiones, Click):
        Conversion_Rate =  safe_divisiones(Conversiones, Click)*100
        return Conversion_Rate
HOJAS["Conversion_Rate"] = conversion_rate(HOJAS["conversiones"],HOJAS["clics"])

    # Calculate CPC
def cost_per_click (Gasto_Publicitario, Click):
        Costo_por_click = safe_divisiones(Gasto_Publicitario, Click)
        return Costo_por_click
HOJAS["Costo_por_click"] = cost_per_click(HOJAS["gasto_publicitario"],HOJAS["clics"])

    # Calculate CPM
def cost_per_mile (Gasto_Publicitario, Impresiones):
        Costo_por_mil_vistas =  safe_divisiones(Gasto_Publicitario, Impresiones)*1000
        return Costo_por_mil_vistas
HOJAS["Costo_por_mil_vistas"] = cost_per_mile(HOJAS["gasto_publicitario"],HOJAS["impresiones"])

    # Calculate CPA
def cost_per_adquisition (Gasto_Publicitario, Conversiones):
        Costo_Por_Adquisicion = safe_divisiones(Gasto_Publicitario, Conversiones)
        return Costo_Por_Adquisicion  
HOJAS["Costo_Por_Adquisicion"] = cost_per_adquisition(HOJAS["gasto_publicitario"],HOJAS["conversiones"])
          
    # Calculate Revenue
def Revenue (Conversiones, Ingreso_por_conversion):
        revenue =  safe_multiplication(Conversiones, Ingreso_por_conversion)
        return revenue
HOJAS["revenue"] = Revenue(HOJAS["conversiones"],HOJAS["ingreso_por_conversion"])

    # Calculate ROAS
def ROAS (Ingresos , Gasto_publicitario):
        roas =  safe_divisiones(Ingresos, Gasto_publicitario)
        return roas
HOJAS["roas"] = ROAS(HOJAS["revenue"],HOJAS["gasto_publicitario"])

    # Calculate Advertising Result
def advertising_result(Ingresos, Gastos_publicitario):
        Resultados_Publicitarios = safe_rest(Ingresos, Gastos_publicitario)
        return Resultados_Publicitarios
HOJAS["Resultados_Publicitarios"] = advertising_result(HOJAS["revenue"],HOJAS["gasto_publicitario"])

display(HOJAS)

#TESTING
#ARRANGE
"""
entrada_1 = pd.Series([230,80,100])
entrada_2 = pd.Series([180,-5,0])
resultado_real = advertising_result(entrada_1, entrada_2)
assert resultado_real.iloc[0] == 50.0
assert pd.isna(resultado_real.iloc[1])
assert pd.isna(resultado_real.iloc[2])
print("Todas las pruebas pasaron")
"""
def ordenar_por_metricas(df, columna, descendente = True):
        ranking = df.sort_values(by=columna, ascending= descendente)
        return ranking
ranking_tiendas = ordenar_por_metricas(HOJAS, "Resultados_Publicitarios")
print(ranking_tiendas)

def mas_alto(df, columna):
        El_Mas_alto = df[columna].idxmax()
        Reales_columnas = df.loc[El_Mas_alto]
        return Reales_columnas
Resultado_esperado = mas_alto(HOJAS, "roas")
print(Resultado_esperado)

def suma_columnas(df, columna,tienda):
        tabla = df.groupby(tienda)[columna].sum()
        tabla_final = df[columna].sum()
        return tabla, tabla_final
Suma_esperada = suma_columnas(HOJAS, "gasto_publicitario", "campana")
print(Suma_esperada)

def mas_alto_revenue(df, columna):
        El_Mas_alto = df[columna].idxmax()
        Reales_columnas = df.loc[El_Mas_alto]
        return Reales_columnas
Resultado_esperado = mas_alto(HOJAS, "ingreso_por_conversion")
print(Resultado_esperado)

def suma_columnas_revenue(df, columna,tienda):
        tabla = df.groupby(tienda)[columna].sum()
        tabla_final = df[columna].sum()
        return tabla, tabla_final
Suma_esperada = suma_columnas(HOJAS, "ingreso_por_conversion", "campana")
print(Suma_esperada)

def graficos_roas(TIENDAS, VALORES):#CREAMOS LA FUNCION
        plt.figure(figsize=(10,9)) #CREAMOS EL ESPACIO DE LA FIGURA VISUAL
        plt.bar(TIENDAS, VALORES) #CREAMOS LAS BARRAS

        plt.title("COMPARATION OF ROAS BETWEEN CAMPAINGS")
        plt.xlabel("Campaigns")
        plt.ylabel("Values")

        plt.tight_layout()
        plt.show()

Grafico_barras = graficos_roas(HOJAS["campana"],HOJAS["roas"])
print(Grafico_barras)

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

Comparacion = graficos_comparacion(HOJAS["campana"], HOJAS["revenue"], HOJAS["gasto_publicitario"])
print(Comparacion)

def graficos_vivos_roas(df,CAMPANA, ROAS):
        fig = px.bar(
                df,
                x = CAMPANA,
                y = ROAS,
                barmode = "group",
                title = "Comparacion de ROAS de las campañas"
        )
        fig.show()

grafico_vivo = graficos_vivos_roas(HOJAS,"campana","roas")
print(grafico_vivo)

def grafico_vivo_comparacion(df,CAMPANA, REVENUE, titulo):
        fig = px.bar(
                df,
                x=CAMPANA,
                y = REVENUE,
                barmode = "group",
                title = titulo
        )
        return fig
fig_comparison = grafico_vivo_comparacion(
        HOJAS,
        "campana",
        ["revenue", "gasto_publicitario"],
        "Comparacion de Revenue con Gasto Publicitario",
)
fig_comparison.show()
#DATA ANALYSIS

    # Compare campaign performance
    # Identify the highest ROAS
    # Calculate total advertising expenditure
    # Calculate total revenue
#DATA VISUALIZATION
    # Generate comparative charts
#DASHBOARD THROUGH STREAMLIT