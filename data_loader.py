from IPython.display import display
import pandas as pd
import openpyxl
#IMPORTAMOS EL  EXCEL
def load_data(ruta_excel):
    df=pd.read_excel(ruta_excel)
    return df
def validation_data(df):
    #IDENTIFY ROWS AND COLUMNS 
    print("Filas:",len(df.axes[0]), "Columnas:",len(df.axes[1]))
    #IDENTIFY MISSING VALUES 
    print("Nulos por columna:" ,df.isna().sum(axis=0))
    print("Duplicados:", df.duplicated().sum())
    print("Impresiones Negativas:",(df["impresiones"]<0).any())
    print("Gasto NEgativo:", (df["gasto_publicitario"]<0).any())

