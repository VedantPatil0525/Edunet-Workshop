carbon_footprint = 500

is_sustainable = carbon_footprint <= 400

print(f"Is the city sustainable? {is_sustainable}")



climate_data = [

    {"city": "City A", "temperature": 25, "carbon_footprint": 500},

    {"city": "City B", "temperature": 30, "carbon_footprint": 350},

    {"city": "City C", "temperature": 22, "carbon_footprint": 600},

    {"city": "City D", "temperature": 15, "carbon_footprint": 200},

    {"city": "City E", "temperature": 28, "carbon_footprint": 450},

]



for city_info in climate_data:

    city = city_info["city"]

    carbon = city_info["carbon_footprint"]

    is_sustainable = carbon <= 400

    print(f"{city} - Sustainable: {is_sustainable}")