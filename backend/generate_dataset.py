import pandas as pd
import numpy as np
import random
import os
import time
from duckduckgo_search import DDGS

def generate_cars(num_cars=400):
    brands_models = {
        'Toyota': ['Camry', 'Corolla', 'RAV4', 'Highlander', 'Prius', 'Supra', 'Tacoma'],
        'Honda': ['Civic', 'Accord', 'CR-V', 'Pilot', 'Fit', 'Ridgeline'],
        'Ford': ['Mustang', 'F-150', 'Explorer', 'Escape', 'Bronco', 'Ranger'],
        'Tesla': ['Model 3', 'Model S', 'Model X', 'Model Y'],
        'BMW': ['3 Series', '5 Series', 'X3', 'X5', 'M4', 'M8'],
        'Audi': ['A4', 'A6', 'Q5', 'Q7', 'e-tron', 'R8'],
        'Mercedes-Benz': ['C-Class', 'E-Class', 'GLC', 'GLE', 'S-Class', 'G-Class'],
        'Volkswagen': ['Jetta', 'Passat', 'Tiguan', 'Atlas', 'Golf', 'ID.4'],
        'Hyundai': ['Elantra', 'Sonata', 'Tucson', 'Santa Fe', 'Palisade', 'Ioniq 5'],
        'Kia': ['Forte', 'Optima', 'Sportage', 'Sorento', 'Telluride', 'EV6'],
        'Porsche': ['911', 'Cayenne', 'Macan', 'Panamera', 'Taycan'],
        'Maserati': ['Ghibli', 'Quattroporte', 'Levante', 'GranTurismo']
    }
    
    fuel_types = ['Gasoline', 'Diesel', 'Electric', 'Hybrid']
    body_types = ['Sedan', 'SUV', 'Truck', 'Coupe', 'Hatchback', 'Wagon']
    transmissions = ['Automatic', 'Manual']
    use_cases = ['City', 'Family', 'Long Drive', 'Performance', 'Off-road']
    
    print("Fetching real car images from DuckDuckGo...")
    cool_car_images = {}
    for brand, models in brands_models.items():
        for model in models:
            query = f"2023 {brand} {model} car high resolution -stock"
            try:
                results = list(DDGS().images(query, max_results=1))
                if results:
                    cool_car_images[f"{brand}_{model}"] = results[0]['image']
                else:
                    cool_car_images[f"{brand}_{model}"] = "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&q=80&w=600"
                time.sleep(0.3)
            except Exception as e:
                cool_car_images[f"{brand}_{model}"] = "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&q=80&w=600"
    print("Done caching images.")
    
    data = []
    
    for i in range(num_cars):
        brand = random.choice(list(brands_models.keys()))
        model = random.choice(brands_models[brand])
        year = random.randint(2015, 2024)
        
        # Base logic for specs
        price = random.randint(15000, 80000)
        mileage = random.randint(0, 150000)
        seats = random.choice([2, 4, 5, 7, 8])
        horsepower = random.randint(120, 500)
        
        # Adjust specs based on body type / fuel type
        body_type = random.choice(body_types)
        fuel_type = random.choice(fuel_types)
        
        if body_type in ['SUV', 'Truck']:
            price += 10000
            seats = random.choice([5, 7, 8]) if body_type == 'SUV' else random.choice([2, 4, 5])
        elif body_type == 'Coupe':
            seats = random.choice([2, 4])
            horsepower += 100
        
        if fuel_type == 'Electric' or brand == 'Tesla':
            fuel_type = 'Electric'
            price += 15000
            
        if brand in ['BMW', 'Audi', 'Mercedes-Benz', 'Porsche', 'Tesla', 'Maserati']:
            price += 20000
            
        if brand == 'Porsche':
            horsepower += 150
            if body_type not in ['SUV', 'Coupe', 'Sedan']:
                body_type = 'Coupe'
            if body_type == 'Coupe':
                use_case = 'Performance'
            
        use_case = random.choice(use_cases)
        if body_type == 'SUV' and seats >= 5:
            use_case = random.choice(['Family', 'Long Drive', 'Off-road'])
        elif body_type == 'Coupe' or horsepower > 350:
            use_case = 'Performance'
        elif body_type == 'Truck':
            use_case = random.choice(['Off-road', 'Long Drive'])
        elif fuel_type in ['Electric', 'Hybrid'] and body_type in ['Sedan', 'Hatchback']:
            use_case = random.choice(['City', 'Long Drive', 'Family'])
            
        city_mpg = random.randint(15, 45) if fuel_type != 'Electric' else random.randint(100, 140)
        if fuel_type == 'Hybrid':
            city_mpg += 15
        highway_mpg = int(city_mpg * 1.2)
            
        car = {
            'id': i + 1,
            'brand': brand,
            'model': model,
            'year': year,
            'price': price,
            'fuel_type': fuel_type,
            'body_type': body_type,
            'transmission': random.choice(transmissions),
            'mileage': mileage,
            'seats': seats,
            'horsepower': horsepower,
            'safety_rating': round(random.uniform(3.8, 5.0), 1),
            'city_mpg': city_mpg,
            'highway_mpg': highway_mpg,
            'use_case': use_case,
            'image_url': cool_car_images.get(f"{brand}_{model}", "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&q=80&w=600")
        }
        data.append(car)
        
    df = pd.DataFrame(data)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/cars.csv', index=False)
    print(f"Generated {num_cars} cars and saved to data/cars.csv")

if __name__ == '__main__':
    generate_cars(400)
