import json
import pandas as pd

# Load JSON file
with open("crawled_pages.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("crawled_pages.csv", index=False, encoding="utf-8")
print("✅ Conversion complete. File saved as crawled_pages.csv")
