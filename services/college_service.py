import pandas as pd

data = pd.read_csv("Data/college_dataset.csv")

def recommend_colleges(career):

    # partial match instead of exact match
    filtered = data[data["career"].str.lower().str.contains(career.lower())]

    if filtered.empty:
        filtered = data.sample(3)

    return filtered.head(3).to_dict(orient="records")