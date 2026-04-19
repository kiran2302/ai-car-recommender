import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import os

def create_synthetic_training_data(n_samples=10000):
    """
    Creates a realistic synthetic training dataset.
    Normally here you would load a real Kaggle dataset (e.g. Craigslist used cars).
    We use realistic depreciation math to teach the AI what fair market value is.
    """
    np.random.seed(42)
    brands_models = {
        'Toyota': ['Camry', 'Corolla', 'RAV4'],
        'Honda': ['Civic', 'Accord', 'CR-V'],
        'Ford': ['F-150', 'Explorer', 'Mustang'],
        'Tesla': ['Model 3', 'Model Y', 'Model S'],
        'BMW': ['3 Series', 'X3', 'X5'],
        'Audi': ['A4', 'Q5', 'A6'],
        'Mercedes-Benz': ['C-Class', 'GLC', 'E-Class'],
        'Porsche': ['911', 'Cayenne', 'Macan'],
        'Maserati': ['Ghibli', 'Quattroporte', 'Levante']
    }
    brands = list(brands_models.keys())
    
    base_prices = {
        'Toyota': 26000, 'Honda': 25000, 'Ford': 32000, 'Tesla': 45000, 
        'BMW': 48000, 'Audi': 49000, 'Mercedes-Benz': 53000, 'Porsche': 85000, 'Maserati': 82000
    }
    
    data = []
    current_year = 2024
    
    for _ in range(n_samples):
        brand = np.random.choice(brands)
        year = np.random.randint(2005, 2025)
        
        # Newer cars have less mileage
        age = current_year - year
        if age < 3:
            mileage = np.random.randint(1000, 30000)
        else:
            mileage = np.random.randint(20000, 180000)
            
        # Calculate realistic price
        base = base_prices[brand]
        
        # Depreciation: ~9% per year, plus mileage penalty
        depreciation = (age * 0.09) + (mileage / 10000) * 0.03
        
        # Adjust curve so old cars don't go negative, max 85% dep
        price = base * (1 - min(depreciation, 0.85)) 
        
        # Random market noise (dealers marking up / down)
        price = price * np.random.uniform(0.9, 1.1)
        
        data.append({
            'brand': brand,
            'year': year,
            'mileage': mileage,
            'price': max(2000, int(price)) # Minimum 2k
        })
        
    return pd.DataFrame(data)

def train():
    print("Generating training data...")
    df = create_synthetic_training_data(15000)
    
    X = df[['brand', 'year', 'mileage']]
    y = df['price']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Preprocessing Pipeline (One-hot encode categorical features)
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore'), ['brand'])
        ],
        remainder='passthrough'
    )
    
    # ML Pipeline
    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
    ])
    
    print("Training Random Forest Price Engine...")
    model.fit(X_train, y_train)
    
    score = model.score(X_test, y_test)
    print(f"Model Training Complete! Test R^2 Score (Accuracy): {score:.3f}")
    
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/price_model.pkl')
    print("Saved -> models/price_model.pkl")

if __name__ == '__main__':
    train()
