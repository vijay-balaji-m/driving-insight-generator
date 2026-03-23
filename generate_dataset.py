import pandas as pd
import random

rows = []

for i in range(1000):
    speed = random.randint(10, 80)

    if random.random() < 0.3:
        ttc = round(random.uniform(0.5, 1.5), 2)
    else:
        ttc = round(random.uniform(2.0, 5.0), 2)

    brake_force = round(random.uniform(0.0, 1.0), 2)
    steering_angle = round(random.uniform(-15, 15), 2)

    lane_position = random.choice(["left", "center", "right"])
    weather = random.choice(["clear", "rain", "fog"])

    fcw = 1 if ttc < 1.5 else 0
    fca = 1 if ttc < 1.0 else 0

    rows.append([
        i, speed, ttc, brake_force,
        steering_angle, lane_position,
        weather, fcw, fca
    ])

df = pd.DataFrame(rows, columns=[
    "timestamp", "speed", "ttc", "brake_force",
    "steering_angle", "lane_position",
    "weather", "fcw", "fca"
])

df.to_csv("vehicle_data.csv", index=False)

print("✅ Dataset generated")