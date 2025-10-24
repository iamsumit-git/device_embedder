from fastapi import FastAPI
from app.routes.device import router as device_router

app = FastAPI()

# Include the device processing route
app.include_router(device_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Device Embedder API"}