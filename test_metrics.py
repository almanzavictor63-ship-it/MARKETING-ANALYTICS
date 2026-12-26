import pandas as pd
from test_metrics import advertising_result
def test_metricas():
    entrada_1 = pd.Series([230,80,100])
    entrada_2 = pd.Series([180,-5,0])
    resultado_real = advertising_result(entrada_1, entrada_2)
    assert resultado_real.iloc[0] == 50.0
    assert pd.isna(resultado_real.iloc[1])
    assert pd.resultado_real.iloc[2] == 100.0
    print("Todas las pruebas pasaron")