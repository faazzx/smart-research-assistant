from fastapi import FastAPI
from routers import ingest
from routers import ingest, query

app = FastAPI()

@app.get("/start")
def start():
    return {"message" :"hello"}


app.include_router(ingest.router)
app.include_router(query.router)