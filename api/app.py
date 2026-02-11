from fastapi import UploadFile, File
import pandas as pd
from utils.validators import validate_csv
from fastapi import FastAPI
import joblib
import numpy as np

# Create FastAPI app
app = FastAPI(title="Cloud-Native ML Prediction API")

# Load trained model
model = joblib.load("model/saved_model.pkl")

@app.get("/")
def read_root():
    return {"message": "ML model API is running"}

@app.post("/predict")
def predict(price: float, promotion: int):
    """
    Predict sales based on price and promotion.
    """
    input_data = np.array([[price, promotion]])
    prediction = model.predict(input_data)

    return {
        "predicted_sales": float(prediction[0])
    }
@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    # Read uploaded CSV file
    df = pd.read_csv(file.file)

    # Validate CSV structure
    validate_csv(df)

    # Load trained ML model
    model = joblib.load("model/saved_model.pkl")

    # Select required features
    X = df[["price", "promotion"]]

    # Generate predictions
    predictions = model.predict(X)

    # Add predictions to dataframe
    df["predicted_sales"] = predictions

    # Return results
    return df.to_dict(orient="records")
