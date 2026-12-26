from data_loader import load_data
from data_loader import validation_data
from metrics import add_all_metrics
from charts import graficos_vivos_roas, grafico_vivo_comparacion
DATOS = r"C:\Users\Usuario\Desktop\PROYECTO MARKETING\campanas_marketing.xlsx"

hojas = load_data(DATOS)
Validacion = validation_data(hojas)
hojas = add_all_metrics(hojas)
fig_roas = graficos_vivos_roas(hojas, "campana", "roas")
fig_roas.show()
fig_comp = grafico_vivo_comparacion(
    hojas,
    "campana",  
    ["revenue","gasto_publicitario"],
    "Comparacion de revenue y gasto publicitario por campaña"
)
fig_comp.show()