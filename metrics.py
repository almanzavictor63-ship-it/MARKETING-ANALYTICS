import pandas as pd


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

    # Calculate Conversion Rate

def conversion_rate (Conversiones, Click):
        Conversion_Rate =  safe_divisiones(Conversiones, Click)*100
        return Conversion_Rate

    # Calculate CPC
def cost_per_click (Gasto_Publicitario, Click):
        Costo_por_click = safe_divisiones(Gasto_Publicitario, Click)
        return Costo_por_click

    # Calculate CPM
def cost_per_mile (Gasto_Publicitario, Impresiones):
        Costo_por_mil_vistas =  safe_divisiones(Gasto_Publicitario, Impresiones)*1000
        return Costo_por_mil_vistas

    # Calculate CPA
def cost_per_adquisition (Gasto_Publicitario, Conversiones):
        Costo_Por_Adquisicion = safe_divisiones(Gasto_Publicitario, Conversiones)
        return Costo_Por_Adquisicion  
          
    # Calculate Revenue
def Revenue (Conversiones, Ingreso_por_conversion):
        revenue =  safe_multiplication(Conversiones, Ingreso_por_conversion)
        return revenue

    # Calculate ROAS
def ROAS (Ingresos , Gasto_publicitario):
        roas =  safe_divisiones(Ingresos, Gasto_publicitario)
        return roas

    # Calculate Advertising Result
def advertising_result(Ingresos, Gastos_publicitario):
        Resultados_Publicitarios = safe_rest(Ingresos, Gastos_publicitario)
        return Resultados_Publicitarios


def add_all_metrics(df):
    df = df.copy()
    df["ctr"] = CTR(df["clics"], df["impresiones"])
    df["Conversion_Rate"] = conversion_rate(df["conversiones"], df["clics"])
    df["Costo_por_click"] = cost_per_click(df["gasto_publicitario"],df["clics"])
    df["Costo_por_mil_vistas"] = cost_per_mile(df["gasto_publicitario"],df["impresiones"])
    df["Costo_Por_Adquisicion"] = cost_per_adquisition(df["gasto_publicitario"],df["conversiones"])
    df["revenue"] = Revenue(df["conversiones"],df["ingreso_por_conversion"])
    df["roas"] = ROAS(df["revenue"],df["gasto_publicitario"])
    df["Resultados_Publicitarios"] = advertising_result(df["revenue"],df["gasto_publicitario"])
    return df