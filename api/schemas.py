from pydantic import BaseModel

class PredictionInput(BaseModel):
    price: float
    promotion: int

class PredictionOutput(BaseModel):
    predicted_sales: float
