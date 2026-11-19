from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
import joblib
import pandas as pd

from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

# Allow requests from React frontend
# ------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# load model 
# --------------------------

model=joblib.load("model.pkl")


# input schema
# -------------------------

class HouseFeature(BaseModel):
    bedrooms:int=Field(gt=0,description="Total number of bedrooms")
    bathrooms:float=Field(gt=0,description="Total number of bathrooms")
    floors:int=Field(gt=0,description="total number of floor")
    waterfront:int=Field(ge=0,le=1,description="waterfront '0' or '1' ")
    view:float=Field(ge=0,le=4,description="scale the view of house between 0 to 4")
    condition:float=Field(ge=0,le=5,description="scale the house condition 0 to 5")

# Home API
# ----------------------

@app.get("/")
def Home():
    return{
        "message":" House Prediction API",
        "Status":"Running",
        "endpoint":"Send post request to /predict"
    }

# Main API
# ---------------------

@app.post("/predict")
def Predict(data:HouseFeature):
    try:
        input=pd.DataFrame([{
            "bedrooms":data.bedrooms,
            "bathrooms":data.bathrooms,
            "floors":data.floors,
            "waterfront":data.waterfront,
            "view":data.view,
            "condition":data.condition,
        }])
        Predicted=model.predict(input)[0]
        price_usd=Predicted
        return{
            "predicted_price":f"${price_usd:.0f}",
            "predicted_price_short":f"${Predicted:.0f}"
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"somethings wrong {e}"
        )