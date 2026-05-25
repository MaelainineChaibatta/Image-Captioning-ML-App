from io import BytesIO
from fastapi import FastAPI ,File ,UploadFile ,Form ,HTTPException
from PIL import Image 
from app.model_service import FlorenceCaptioner

app = FastAPI(
    title = "Image Captioner API" ,
    description = "Generate image description using Florence Microsoft model",
    version = "1.0.0" 
)

captioner = FlorenceCaptioner()

@app("/")
def home():
    return {
        "message":"Image Captioning API is running "
    }

