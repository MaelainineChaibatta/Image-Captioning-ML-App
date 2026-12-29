# Image Description Studio

Upload a photo and get an AI-generated description of what it shows. Choose a **short**, **detailed**, or **very detailed** caption and see the result beside your image.

The app uses **Streamlit** for the web interface, **FastAPI** for the backend, and Microsoft's pretrained **Florence-2 Base** model to turn images into text. It accepts JPG, JPEG, PNG, and WebP images.

## Demo

![Image Description Studio showing an uploaded butterfly photo beside its generated caption.](images/app-capt.png)

## How it works

![Request flow: the user uploads an image through Streamlit; FastAPI runs Florence-2 inside the backend and returns the caption. Hugging Face supplies the model files when needed.](images/architecture.png)

1. **Upload:** Select an image, choose the level of detail, and click **Generate caption**.
2. **Send:** Streamlit sends the image and your choice to the backend's `POST /caption` endpoint.
3. **Describe:** FastAPI opens the image, converts it to RGB, and passes it to Florence-2. The model uses a different instruction for each detail level.
4. **Display:** The backend returns the caption as JSON, and Streamlit displays it next to the image preview.


## How predictions are served

Florence-2 runs **inside the backend container** using PyTorch and Hugging Face Transformers. On the first caption request, the backend loads `microsoft/Florence-2-base`, downloading its files from Hugging Face if needed. It keeps the model in memory for subsequent requests in that process, so the first request can take longer.

The model uses a CUDA GPU when available and otherwise runs on the CPU. This project uses the pretrained model for predictions; it does not train a new model.

## On Google Cloud

The project was deployed on Google Cloud. The diagram shows the two application containers and their request flow.

The frontend's `API_URL` points to the backend's full `/caption` URL. Both Docker images support a `PORT` environment variable. Locally, Docker Compose connects the containers and keeps downloaded model files in the `hf_cache` volume.

## Former deployment

After deployment, Google Cloud provided this frontend URL: [image-captioning-frontend-1033893503164.us-central1.run.app](https://image-captioning-frontend-1033893503164.us-central1.run.app/).

**This deployment is no longer available.**
