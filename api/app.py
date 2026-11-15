from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.Minimax import Minimax
from core.tic_tac_toe import tic_tac_toe
from api.SolicitudJugada import SolicitudJugada
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(title="Conecta 4 AI API")
ia = Minimax()


# corrobora que la API funciona
@app.get("/api/prueba")
def prueba():
    return {"mensaje": "API funcionando"}








# # PERMITIR PETICIONES DESDE EL FRONTEND
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Permite peticiones desde cualquier origen 
#     # allow_origins=[
#     # "https://conecta4.com" Esto mas adelante para el despliegue
#     # ]
#     allow_credentials=True,
#     allow_methods=["*"],  # Permite POST, GET, OPTIONS, etc.
#     allow_headers=["*"],
# )


@app.post("/api/movimiento-ia")
def jugar_IA(solicitud: SolicitudJugada):
    mecanicas = tic_tac_toe()
    mecanicas.tablero = solicitud.tablero
#    columna_jugador = int(solicitud.columna_jugador)

    #El jugador realiza su movimiento
#    try:
#        mecanicas.movimiento( "x", columna_jugador)
#    except Exception as e:
         #Devuelve un HTTP 400 con el mensaje de error que lanza tu método
#        raise HTTPException(status_code=400, detail=str(e))
    

    if mecanicas.comprobar("x"): #comprueba si gana el jugador
        return {"tablero": mecanicas.tablero, "estado": "GANA_x","columna_ia":None}

    if mecanicas.contar_fichas() == 42: #comprueba si hay empate
        return {"tablero": mecanicas.tablero, "estado": "EMPATE","columna_ia":None}
    
    alpha = float('-inf')
    beta = float('inf')

    copia_tablero = [fila[:] for fila in mecanicas.tablero] #copia profunda del tablero
    puntuacion, columna = ia.algoritmo(copia_tablero,True,7,alpha,beta) #El algoritmo piensa su jugada
    mecanicas.jugada_IA(columna) #El algoritmo realiza su jugada
    
    if mecanicas.comprobar("o"): #se comprueba si gana el algoritmo
        return {"tablero": mecanicas.tablero, "estado": "GANA_o", "columna_ia": columna}


    if mecanicas.contar_fichas() == 42: #comprueba si hay empate
        return {"tablero": mecanicas.tablero, "estado": "EMPATE", "columna_ia": columna}
    
    #si no hay empate y nadie gana la partida sigue
    return{"tablero": mecanicas.tablero, "estado": "EN_PROCESO", "columna_ia": columna}


@app.get("/")
def frontend():
    return FileResponse(FRONTEND_DIR / "jugar-ia.html")


# ruta absoluta hacia frontend
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend" #localiza donde esta el frontend

#conseguimos los archivos del frontend
app.mount(
    "/",
    StaticFiles(
        directory=str(FRONTEND_DIR),
        html=True
    ),
    name="frontend"
)
    
