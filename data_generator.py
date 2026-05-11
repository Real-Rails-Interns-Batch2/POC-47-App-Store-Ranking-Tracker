import pandas as pd
import numpy as np
import random
import json

def generate_mock_data():
    np.random.seed(42)
    categories = ['Social', 'Productivity', 'Travel', 'Finance', 'Games', 'Entertainment']
    apps = [
        "Instagram", "WhatsApp", "LinkedIn", "Uber", "TikTok", "Netflix", "Spotify", "Robinhood", 
        "Roblox", "Notion", "Slack", "Zoom", "Snapchat", "DoorDash", "Airbnb", "Coinbase",
        "Genshin Impact", "Duolingo", "Tinder", "Discord"
    ]
    
    data = []
    
    for i, app_name in enumerate(apps):
        cat = random.choice(categories)
        rank = i + 1
        visibility = random.randint(50, 100)
        
        # history length 10 for better charts
        base_hist = random.randint(40, 90)
        history = [max(0, min(100, base_hist + random.randint(-10, 10))) for _ in range(10)]
        
        growth_val = history[-1] - history[0]
        growth = f"+{growth_val}%" if growth_val > 0 else f"{growth_val}%"
        
        recent_reviews = [
            {"user": f"User_{random.randint(100,999)}", "comment": random.choice([
                "Amazing app, love the new UI!",
                "Has some bugs but overall good.",
                "Terrible update, keeps crashing.",
                "Absolutely essential for my daily life.",
                "Too many ads now, sadly."
            ]), "rating": random.randint(1, 5)}
            for _ in range(3)
        ]
        
        avg_rating = sum(r['rating'] for r in recent_reviews) / len(recent_reviews)
        sentiment = "Positive" if avg_rating >= 4 else "Neutral" if avg_rating >= 2.5 else "Negative"
        
        data.append({
            "rank": rank,
            "name": app_name,
            "category": cat,
            "visibility": visibility,
            "growth": growth,
            "history": json.dumps(history),
            "recent_reviews": json.dumps(recent_reviews),
            "sentiment": sentiment
        })
        
    df = pd.DataFrame(data)
    df.to_csv("mock_rankings.csv", index=False)
    print("Mock data generated at mock_rankings.csv")

if __name__ == "__main__":
    generate_mock_data()
