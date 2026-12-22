"""Create the synthetic sample hotel and flight data (not real prices)."""
import random
import pandas as pd

random.seed(42)
CITIES = ["Delhi", "Mumbai", "Kolkata", "Bengaluru", "Goa", "Jaipur", "Kochi", "Varanasi"]

hotels = []
for city in CITIES:
    for stars in range(2, 6):
        for name in ("Residency", "Grand"):
            hotels.append({"name": f"Sample {city} {name} {stars}*", "city": city,
                           "stars": stars,
                           "price_per_night": stars * 900 + random.randrange(0, 1500, 100)})

flights = []
for origin in CITIES:
    for dest in CITIES:
        if origin == dest:
            continue
        for i, time in enumerate(("06:30", "18:45")):
            flights.append({"flight": f"SM{len(flights) + 100}", "origin": origin,
                            "destination": dest, "departure": time,
                            "price": random.randrange(2800, 9000, 100)})

pd.DataFrame(hotels).to_csv("data/hotels.csv", index=False)
pd.DataFrame(flights).to_csv("data/flights.csv", index=False)
