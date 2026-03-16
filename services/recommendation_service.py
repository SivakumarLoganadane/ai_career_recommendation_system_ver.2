import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("Data/career_dataset.csv")

features = data[['ai_skill','business_skill','design_skill','math_skill']]

def recommend_careers(user_vector):

    similarity = cosine_similarity([user_vector], features)

    scores = similarity[0]

    top_indices = scores.argsort()[-3:][::-1]

    results = []

    for i in top_indices:

        results.append({
            "career": data.iloc[i]["career"],
            "score": round(scores[i]*100,2)
        })

    return results