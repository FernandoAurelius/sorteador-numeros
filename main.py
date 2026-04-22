from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from sorteador import Sorteador

app = FastAPI()

origins = [
    "http://127.0.0.1:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"]
)

@app.get("/")
async def root():
    return {
        "message": "Hello World"
    }


@app.get("/sortear")
async def sortear_numero():
    sorteador = Sorteador()
    return {"numero": sorteador.sortear()}
