import math
import csv
import random

results = []

for i in range(1000):
    velocity = random.uniform(5, 100)
    angle = random.uniform(5, 85)
    gravity = random.uniform(1, 20)

    flight_time = (2 * velocity * math.sin(math.radians(angle))) / gravity

    maximum_height = (velocity ** 2 * math.sin(math.radians(angle)) ** 2) / (2 * gravity)

    distance = (velocity ** 2 * math.sin(math.radians(2 * angle))) / gravity

    results.append([
        velocity,
        angle,
        gravity,
        flight_time,
        maximum_height,
        distance
    ])

with open("projectile_data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Velocity",
        "Angle",
        "Gravity",
        "Flight Time",
        "Maximum Height",
        "Distance"
    ])

    writer.writerows(results)

print("1000 experiments generated!")