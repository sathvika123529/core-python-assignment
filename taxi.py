#TAXI FARE CALCULATION#

def calculate_fare(distance):
    base_fare = 50
    per_km_rate = 10
    return base_fare + (distance * per_km_rate)

def total_trip_fares(trips):
    total = 0
    for i, distance in enumerate(trips, start=1):
        fare = calculate_fare(distance)
        total += fare
        print(f"Trip {i}: ${fare}")
    print(f"Total Fare: ${total}")


# Example
trips = [5, 10, 3]
total_trip_fares(trips)
