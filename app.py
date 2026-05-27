from fastapi import FastAPI
from transformers import pipeline
from pydantic import BaseModel

app = FastAPI()

classifier = pipeline("sentiment-analysis")

class TextInput(BaseModel):
    text:str

@app.get('/')
def home():
    return {"message": "FastAPI app is running"}

@app.post('/predict')
def predict(data: TextInput):
    result=classifier(data.text)

    return{
        "input_text": data.text,
        "prediction": result
    }
