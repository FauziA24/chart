from fastapi import FastAPI
from .routes.chart_routes import router as chart_router
from .routes.indicator_routes import router as indicator_router

app = FastAPI()

# Menambahkan router dari file routes
app.include_router(chart_router, prefix="/charts", tags=["Charts"])
app.include_router(indicator_router, prefix="/indicators", tags=["Indicators"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Chart API"}
