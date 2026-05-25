#######################################################################################
    # Import libraries!
#######################################################################################
from io import BytesIO
from fastapi import FastAPI ,File ,UploadFile ,Form ,HTTPException
from PIL import Image 
from app.model_service import FlorenceCaptioner

#######################################################################################
    # Developping apis with fastapi!
#######################################################################################
app = FastAPI(
    title = "Image Captioner API" ,
    description = "Generate image description using Florence Microsoft model",
    version = "1.0.0" 
)

captioner = FlorenceCaptioner()

# Home endpoint
@app.get("/")
def home():
    return {
        "message":"Image Captioning API is running "
    }

# Caption endpoint
@app.post("/caption")
async def caption_image(
    file: UploadFile= File(...),
    detail_level: str= Form("detailed")
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code = 400,
            detail = "Please Upload a Valid Image!"
        )

    try:
        image_bytes = await file.read()
        image = Image.open(BytesIO(image_bytes)).convert("RGB")

        caption = captioner.generate_caption(
            image = image,
            detail_level = detail_level
        )
        return {
            "filename": file.filename,
            "detail_level": detail_level,
            "caption": caption
        }

    except Exception as e:
        raise HTTPException(
            status_code = 500,
            detail = f"Caption generation failed : {str(e)}"           
        )
