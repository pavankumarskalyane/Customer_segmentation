from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import uvicorn
import numpy as np

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

app = FastAPI()

# Define input format
class CustomerData(BaseModel):
    features: list

@app.post("/predict")
def predict(data: CustomerData):
    X = np.array(data.features).reshape(1, -1)  # single sample
    cluster = model.predict(X)[0]
    return {"cluster": int(cluster)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
