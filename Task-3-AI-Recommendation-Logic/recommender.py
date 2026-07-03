import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import matplotlib.pyplot as plt


print("="*60)
print("AI RECOMMENDATION LOGIC")
print("Learning Path Recommender")
print("="*60)


df = pd.read_csv("learning_paths.csv")


vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(
    df["skills"]
)


def build_profile(skills):

    text = " ".join(skills)

    vector = vectorizer.transform([text])

    return vector


def recommend(skills, top_n=5):

    if len(skills) < 3:

        print("\nPlease enter at least 3 skills.\n")

        return None

    profile = build_profile(skills)

    similarity = cosine_similarity(
        profile,
        tfidf_matrix
    ).flatten()

    indices = np.argsort(similarity)[::-1]

    recommendations = []

    for idx in indices[:top_n]:

        track = df.iloc[idx]["track"]

        score = similarity[idx]

        percent = round(score * 100, 1)

        if score >= 0.70:

            label = "Excellent Match"

        elif score >= 0.40:

            label = "Good Match"

        else:

            label = "Possible Match"

        recommendations.append(

            {
                "Track": track,
                "Score": score,
                "Percent": percent,
                "Label": label
            }

        )

    return pd.DataFrame(recommendations)


def trending():

    copy = df.copy()

    copy["count"] = copy["skills"].apply(

        lambda x: len(x.split())

    )

    top = copy.sort_values(

        "count",

        ascending=False

    )

    return top.head(3)


def plot_results(results):

    names = results["Track"]

    scores = results["Percent"]

    plt.figure(

        figsize=(8,5)

    )

    plt.barh(

        names[::-1],

        scores[::-1]

    )

    plt.xlabel(

        "Match Percentage"

    )

    plt.title(

        "Recommended Learning Paths"

    )

    plt.tight_layout()

    plt.show()


print()

print("Examples")

print(

"python, sql, docker"

)

print(

"tensorflow, pytorch, python"

)

print(

"aws, kubernetes, docker"

)

print()


user_input = input(

"Enter your skills (comma separated): "

)


skills = [

    skill.strip().lower()

    for skill in user_input.split(",")

    if skill.strip()

]


if len(skills) < 3:

    print()

    print(

        "Cold Start Mode"

    )

    print(

        "Popular Learning Paths"

    )

    print()

    popular = trending()

    print(

        popular[["track"]]

    )

else:

    output = recommend(

        skills

    )

    print()

    print(

        "Top Recommendations"

    )

    print()

    print(

        output.to_string(

            index=False

        )

    )

    plot_results(

        output

    )


print()

print("="*60)

print(

"Recommendation session completed."

)

print("="*60)