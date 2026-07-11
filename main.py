from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class DatosFiniquito(BaseModel):
    sueldo_base: float
    años_servicio: int

@app.post("/calcular")
def calcular(datos: DatosFiniquito):
    # Lógica chilena: Tope de 11 años de indemnización
    años_tope = min(datos.años_servicio, 11)
    indemnizacion = datos.sueldo_base * años_tope
    
    return {
        "sueldo_base": datos.sueldo_base,
        "años_computables": años_tope,
        "total_indemnizacion": indemnizacion,
        "nota": "Calculado según tope legal de 11 años"
    }
