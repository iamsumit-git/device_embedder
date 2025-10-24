from fastapi import APIRouter, UploadFile, HTTPException, BackgroundTasks
from app.services.process_device import process_device_file
import os

router = APIRouter()

@router.post("/process-json/")
async def process_json(file: UploadFile, background_tasks: BackgroundTasks):
    if not file.filename.endswith(".json"):
        raise HTTPException(status_code=400, detail="Only JSON files are supported.")
    
    # Save the uploaded file temporarily
    temp_file_path = f"./temp/{file.filename}"
    os.makedirs("./temp", exist_ok=True)
    with open(temp_file_path, "wb") as temp_file:
        temp_file.write(await file.read())
    
    # Extract device name from filename
    device_name = os.path.splitext(file.filename)[0]
    
    # Add the processing task to the background
    background_tasks.add_task(process_device_file, temp_file_path, device_name)
    
    return {"message": f"Processing {device_name} in the background"}