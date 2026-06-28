from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import os
from preprocess import preprocess

# =====================
# LOAD MODEL
# =====================
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model')

print("Loading model IndoBERT...")
tokenizer  = AutoTokenizer.from_pretrained(MODEL_PATH)
model      = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
device     = torch.device('cpu')
model.to(device)
model.eval()
print("✅ Model berhasil diload!")

# =====================
# FASTAPI APP
# =====================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # izinkan semua origin (termasuk extension)
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================
# REQUEST MODEL
# =====================
class KomentarRequest(BaseModel):
    komentar: str

# =====================
# ENDPOINT PREDIKSI
# =====================
@app.post("/predict")
def predict(request: KomentarRequest):
    teks_bersih = preprocess(request.komentar)
    
    inputs = tokenizer(
        teks_bersih,
        return_tensors='pt',
        truncation=True,
        padding=True,
        max_length=128
    )
    inputs = {key: val.to(device) for key, val in inputs.items()}
    
    with torch.no_grad():
        outputs    = model(**inputs)
        probs      = torch.softmax(outputs.logits, dim=1)
        confidence = probs[0][1].item() * 100

    if confidence >= 80:
        label = "judi"
        pesan = "Komentar ini Judi Online"
        emoji = "🔴"
    elif confidence >= 65:
        label = "ragu"
        pesan = "Sepertinya Komentar Judi Online"
        emoji = "🟡"
    else:
        label = "aman"
        pesan = "Bukan Komentar Judi Online"
        emoji = "🟢"

    return {
        "komentar"  : request.komentar,
        "label"     : label,
        "pesan"     : pesan,
        "emoji"     : emoji,
        "confidence": round(confidence, 2)
    }

# =====================
# ENDPOINT CEK SERVER
# =====================
@app.get("/")
def root():
    return {"status": "server jalan!", "model": "IndoBERT Judol Detector"}