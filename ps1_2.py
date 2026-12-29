import requests
import matplotlib.pyplot as plt

# Assumption: fetching sample student records from dummyjson API
url = "https://dummyjson.com/users?limit=8"

response = requests.get(url, timeout=10)
users = response.json().get("users", [])

names = []
scores = []

for user in users:
    names.append(user["firstName"])
    # using the numeric 'weight' field as a stand-in for test score
    scores.append(user["weight"])

avg_score = sum(scores) / len(scores)
print("Average Score:", round(avg_score, 2))

plt.bar(names, scores)
plt.axhline(avg_score, color="red", linestyle="--", label="Average")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.tight_layout()
plt.savefig("scores_chart.png")
print("Chart saved as scores_chart.png")
