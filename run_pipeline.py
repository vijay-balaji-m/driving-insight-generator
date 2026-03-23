from app.pipeline import process_csv

results = process_csv("vehicle_data.csv", limit=5)

for r in results:
    print(r)