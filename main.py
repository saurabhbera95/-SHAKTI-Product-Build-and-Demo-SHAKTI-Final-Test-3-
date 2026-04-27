import json
from src.ingestion import load_data
from src.pipeline import run_pipeline
import os
print(os.getcwd())

with open("config/config.json") as f:
    cfg = json.load(f)

df = load_data()

# failure test
df.loc[0, "supply"] = -10

results = run_pipeline(df, cfg)

with open("output.json", "w") as f:
    json.dump(results, f, indent=2)

print("Pipeline executed successfully")