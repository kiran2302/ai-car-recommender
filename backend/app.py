import streamlit as st
import torch
import torch.nn as nn
import torch.nn.functional as F
import joblib
import pickle
import pandas as pd
import numpy as np

# --- 1. DEFINE THE BRAIN STRUCTURE ---
class CarPricePredictor(nn.Module):
    def __init__(self, input_features):
        super(CarPricePredictor, self).__init__()
        self.layer1 = nn.Linear(input_features, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output_layer = nn.Linear(32, 1)
        
    def forward(self, x):
        x = F.relu(self.layer1(x))
        x = F.relu(self.layer2(x))
        x = self.output_layer(x)
        return x

# --- 2. LOAD FILES ONCE ---
@st.cache_resource
def load_assets():
    with open('models/pytorch_columns.pkl', 'rb') as f:
        model_columns = pickle.load(f)
        
    scaler = joblib.load('models/pytorch_scaler.pkl')
    
    model = CarPricePredictor(input_features=len(model_columns))
    model.load_state_dict(torch.load('models/pytorch_car_model.pth'))
    model.eval()
    
    return model, scaler, model_columns

model, scaler, model_columns = load_assets()

# --- 3. BUILD THE UI ---
st.set_page_config(page_title="AI Car App", page_icon="🚗", layout="centered")

st.title("🚗 Raleigh Car Price Predictor")
st.write("Enter the details below, and the AI will calculate the fair market value based on what it learned!")

brands = ['Toyota', 'Honda', 'Ford', 'Tesla', 'BMW', 'Audi', 'Mercedes-Benz', 'Porsche', 'Maserati']

col1, col2 = st.columns(2)
with col1:
    brand = st.selectbox("Car Brand", brands)
    year = st.slider("Year", 2005, 2025, 2018)

with col2:
    mileage = st.number_input("Mileage (Miles)", min_value=1000, max_value=250000, value=65000)

st.markdown("---")

if st.button("Calculate PyTorch Price", use_container_width=True):
    # 1. Recreate the Human Input
    input_data = pd.DataFrame([{
        'brand': brand,
        'year': year,
        'mileage': mileage
    }])
    
    # 2. Convert text cleanly using pandas dummies
    input_data_encoded = pd.get_dummies(input_data, columns=['brand'])
    
    # 3. Match the AI's exact expectation (Fill missing brands with 0)
    input_data_encoded = input_data_encoded.reindex(columns=model_columns, fill_value=0)
    
    # 4. Scale down big numbers
    scaled_data = scaler.transform(input_data_encoded)
    
    # 5. Tensor it!
    car_tensor = torch.FloatTensor(scaled_data)
    
    # 6. Ask PyTorch
    with torch.no_grad():
        predicted_price = model(car_tensor).item()
        
    st.balloons()
    st.success(f"### 🤖 North Carolina Market Value: ${predicted_price:,.2f}")
    
    # Explain how it works (Bonus)
    st.info(f"**Under the hood:** PyTorch took these 3 inputs, expanded them into {len(model_columns)} formatted features, pushed them through a 64x32 Feedforward Neural Network, and predicted this price instantly!")
