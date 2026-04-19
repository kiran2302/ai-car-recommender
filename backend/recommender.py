import pandas as pd
import numpy as np

def safe_sample(df, n=10):
    if len(df) <= n:
        return df
    return df.sample(n)

class CarRecommender:
    def __init__(self, data_path='data/cars.csv'):
        self.df = pd.read_csv(data_path)
        
    def recommend(self, preferences, limit=10):
        scores = []
        explanations = []
        
        for idx, row in self.df.iterrows():
            score = 0
            explanation_parts = []
            
            # Budget fit 
            budget = preferences.get('budget', None)
            if budget and budget > 0:
                if row['price'] <= budget:
                    score += 30
                    explanation_parts.append(f"Fits well under your budget (${row['price']})")
                elif row['price'] <= budget * 1.15:
                    score += 15
                    explanation_parts.append(f"Slightly over your budget (${row['price']})")
                    
            # Fuel match
            pref_fuel = preferences.get('fuel_type', 'Any')
            if pref_fuel != 'Any' and row['fuel_type'] == pref_fuel:
                score += 15
                explanation_parts.append(f"Matches desired fuel ({row['fuel_type']})")
                
            # Body type match
            pref_body = preferences.get('body_type', 'Any')
            if pref_body != 'Any' and row['body_type'] == pref_body:
                score += 20
                explanation_parts.append(f"Correct body type ({row['body_type']})")

            # Mileage fit
            max_mileage = preferences.get('mileage', None)
            if max_mileage and max_mileage > 0:
                if row['mileage'] <= max_mileage:
                    score += 10
                    explanation_parts.append("Meets your mileage requirements")
                    
            # Brand preference
            pref_brand = preferences.get('brand', 'Any')
            if pref_brand != 'Any' and row['brand'] == pref_brand:
                score += 10
                explanation_parts.append(f"Your preferred brand ({row['brand']})")
                
            # Use case fit
            pref_use_case = preferences.get('use_case', 'Any')
            if pref_use_case != 'Any' and row['use_case'] == pref_use_case:
                score += 15
                explanation_parts.append(f"Perfect for {row['use_case']} usage")
                
            # Seats fit (bonus/filter)
            pref_seats = preferences.get('seats', None)
            if pref_seats and pref_seats > 0:
                if row['seats'] < pref_seats:
                    score -= 50 # Severe penalty for not enough seats
                elif row['seats'] == pref_seats:
                    score += 10
                    explanation_parts.append(f"Exactly {row['seats']} seats")
                
            scores.append(score)
            
            if len(explanation_parts) > 0:
                explanations.append(" • ".join(explanation_parts[:2])) # Top 2 reasons
            else:
                explanations.append("A solid all-around alternative.")
                
        results = self.df.copy()
        results['match_score'] = scores
        results['why_recommended'] = explanations
        
        # Sort and get top
        top_matches = results.sort_values(by='match_score', ascending=False)
        return top_matches.head(limit).to_dict('records')

    def get_rows(self, preferences=None):
        rows = []
        
        # Recommended for You
        has_active_prefs = False
        if preferences:
            for k, v in preferences.items():
                if v and str(v).lower() != 'any' and v != 0:
                    has_active_prefs = True
                    break
                    
        if has_active_prefs:
            recs = self.recommend(preferences, limit=10)
            if recs:
                rows.append({"title": "Recommended for You", "cars": recs})
                
        # Best Under Your Budget
        budget = preferences.get('budget', 30000) if preferences else 30000
        if not budget or budget == 0: budget = 30000
        budget_cars = self.df[self.df['price'] <= budget].sort_values(by='price', ascending=False).head(10)
        rows.append({"title": "Best Under Your Budget", "cars": budget_cars.to_dict('records')})
        
        # Family Cars
        family_cars = safe_sample(self.df[self.df['use_case'] == 'Family'], 10)
        rows.append({"title": "Family Cars", "cars": family_cars.to_dict('records')})
        
        # High Mileage Picks (as in high efficiency)
        high_mpg_picks = self.df[self.df['city_mpg'] >= 30].sort_values(by='city_mpg', ascending=False).head(10)
        rows.append({"title": "High Fuel Efficiency Picks", "cars": high_mpg_picks.to_dict('records')})
        
        # Performance Cars
        performance_cars = safe_sample(self.df[self.df['use_case'] == 'Performance'], 10)
        rows.append({"title": "Performance Cars", "cars": performance_cars.to_dict('records')})
        
        return rows
