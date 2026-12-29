from io import BytesIO
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from PIL import Image
from app.model_service import FlorenceCaptioner
import traceback

app = FastAPI(
    title="Image Captioning API",
    description="Generate image descriptions using a pretrained vision-language model",
    version="1.0.0"
)

captioner = None

def get_captioner():
    global captioner

    if captioner is None:
        captioner = FlorenceCaptioner()

    return captioner

@app.get("/")
def home():
    return {
        "message": "Image Captioning API is running."
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

@app.post("/caption")
async def caption_image(
    file: UploadFile = File(...),
    detail_level: str = Form("detailed")
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid image file."
        )

    try:
        image_bytes = await file.read()
        image = Image.open(BytesIO(image_bytes)).convert("RGB")

        model = get_captioner()

        caption = model.generate_caption(
            image=image,
            detail_level=detail_level
        )

        return {
            "filename": file.filename,
            "detail_level": detail_level,
            "caption": caption
        }

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Caption generation failed: {str(e)}"
        )