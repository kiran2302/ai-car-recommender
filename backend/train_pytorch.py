import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import pandas as pd
import numpy as np
import joblib
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Import the synthetic data generator from the existing model
from train_model import create_synthetic_training_data

# --- PyTorch Architecture ---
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

def train():
    print("Generating synthetic local training data...")
    df = create_synthetic_training_data(15000)
    
    # Preprocessing
    # Separate Inputs (X) and Target (y)
    X = df[['brand', 'year', 'mileage']]
    y = df['price']
    
    # 1. Handle Categorical Data (One-Hot Encoding)
    X = pd.get_dummies(X, columns=['brand'], drop_first=True)
    X = X * 1 # Convert booleans to 1/0
    
    # Save the exact column layout so the Streamlit app knows exactly what the AI expects
    model_columns = list(X.columns)
    
    # 2. Train/Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Scale numerical data (only scale 'year' and 'mileage')
    # Actually wait! If we do StandardScaler on everything, it's fine for PyTorch! 
    # Let's scale the whole X_train array.
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 4. Convert to PyTorch Tensors
    X_train_tensor = torch.FloatTensor(X_train_scaled)
    X_test_tensor = torch.FloatTensor(X_test_scaled)
    y_train_tensor = torch.FloatTensor(y_train.values).unsqueeze(1)
    y_test_tensor = torch.FloatTensor(y_test.values).unsqueeze(1)
    
    input_num = X_train_tensor.shape[1]
    model = CarPricePredictor(input_features=input_num)
    
    print(f"\\nAI Architecture:\\n{model}")
    print(f"Training on {input_num} features for 500 epochs...")
    
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    epochs = 500
    
    for epoch in range(epochs):
        optimizer.zero_grad()
        predictions = model(X_train_tensor)
        loss = criterion(predictions, y_train_tensor)
        loss.backward()
        optimizer.step()
        
        if epoch % 100 == 0:
            print(f"Epoch {epoch} | Average Training Error (MSE): {loss.item():.2f}")
            
    print("Training Complete! Evaluating on test set...")
    model.eval()
    with torch.no_grad():
        test_predictions = model(X_test_tensor)
        human_grader = nn.L1Loss()
        average_miss = human_grader(test_predictions, y_test_tensor)
        print(f"\\nFINAL EVALUATION: PyTorch model misses price on average by ${average_miss.item():.2f}")
        
    # Save the entire pipeline
    os.makedirs("models", exist_ok=True)
    
    # Save AI Brain
    torch.save(model.state_dict(), 'models/pytorch_car_model.pth')
    
    # Save Scaler
    joblib.dump(scaler, 'models/pytorch_scaler.pkl')
    
    # Save Columns Mapping
    with open('models/pytorch_columns.pkl', 'wb') as f:
        pickle.dump(model_columns, f)
        
    print("\\nSuccess! Saved to:")
    print(" - models/pytorch_car_model.pth")
    print(" - models/pytorch_scaler.pkl")
    print(" - models/pytorch_columns.pkl")


if __name__ == '__main__':
    train()
