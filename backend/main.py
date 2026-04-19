from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Any
import joblib
import pandas as pd
from recommender import CarRecommender

app = FastAPI()

try:
    price_model = joblib.load('models/price_model.pkl')
except:
    print("Warning: ML price model not found, run train_model.py")
    price_model = None

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recommender = CarRecommender('data/cars.csv')

class Preferences(BaseModel):
    budget: Optional[int] = 0
    brand: Optional[str] = "Any"
    fuel_type: Optional[str] = "Any"
    body_type: Optional[str] = "Any"
    mileage: Optional[int] = 0
    use_case: Optional[str] = "Any"
    seats: Optional[int] = 0

@app.post("/recommend")
def get_recommendations(prefs: Preferences):
    return recommender.recommend(prefs.dict())

@app.post("/rows")
def get_rows(prefs: Preferences):
    return {"rows": recommender.get_rows(prefs.dict())}

class EvaluationRequest(BaseModel):
    brand: str
    year: int
    mileage: int
    asking_price: int

@app.post("/evaluate-price")
def evaluate_price(req: EvaluationRequest):
    if not price_model:
        return {"error": "Pricing model not found on server"}
    
    input_df = pd.DataFrame([{
        'brand': req.brand,
        'year': req.year,
        'mileage': req.mileage
    }])
    
    predicted_price = int(price_model.predict(input_df)[0])
    diff = req.asking_price - predicted_price
    diff_percent = round((diff / predicted_price) * 100, 1)
    
    if diff_percent < -10:
        score = "Great Deal! 🟢"
        color = "text-green-500"
    elif diff_percent <= 10:
        score = "Fair Price 🟡"
        color = "text-yellow-500"
    else:
        score = "Overpriced 🔴"
        color = "text-netflix-red"
        
    message = f"The AI Fair Market Value is ${predicted_price:,}. The seller is asking {abs(diff_percent)}% {'more' if diff > 0 else 'less'} than standard market rates."
    
    # Generate 5-Year Depreciation Curve by asking the AI to predict an older car with higher mileage
    curve = [{"year": 2024, "value": predicted_price}]
    for i in range(1, 6):
        future_df = pd.DataFrame([{
            'brand': req.brand,
            'year': req.year - i,
            'mileage': req.mileage + (i * 12000) # Assumes 12k miles driven per year
        }])
        future_price = int(price_model.predict(future_df)[0])
        curve.append({"year": 2024 + i, "value": future_price})
    
    return {
        "predicted_price": predicted_price,
        "asking_price": req.asking_price,
        "difference": diff,
        "difference_percent": diff_percent,
        "score": score,
        "color": color,
        "message": message,
        "depreciation_curve": curve
    }

@app.get("/filter-options")
def get_filter_options():
    df = recommender.df
    return {
        "brands": sorted(df['brand'].unique().tolist()),
        "fuel_types": sorted(df['fuel_type'].unique().tolist()),
        "body_types": sorted(df['body_type'].unique().tolist()),
        "use_cases": sorted(df['use_case'].unique().tolist())
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
