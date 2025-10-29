from fastapi import FastAPI
from api import invoice, health

app = FastAPI()

app.include_router(invoice.router)
app.include_router(health.router)
