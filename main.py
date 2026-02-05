import pandas as pd

df = pd.read_csv("skills.csv")

career = input("Enter career (Data Scientist / Data Analyst): ")

career_df = df[df["career"] == career]

if career_df.empty:
    print("Career not found")
    exit()

score = 0
max_score = career_df["weight"].sum()

for _, row in career_df.iterrows():
    level = int(input(f"Your level in {row['skill']} (0-5): "))
    score += min(level, row["weight"])

readiness = int((score / max_score) * 100)

print("\nReadiness:", readiness, "%")

if readiness >= 70:
    print("You are almost ready 👍")
else:
    print("Need more practice 📘")
