# Ques6.py
import pandas as pd
import matplotlib.pyplot as plt
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["schoolDB"]
col = db["grades"]

# Load data into Pandas
docs = list(col.find({}))
if not docs:
    print("No grade documents found.")
else:
    df = pd.DataFrame(docs)

    # Compute average grade per subject
    avg_grade_df = df.groupby("subject")["grade"].mean().reset_index()

    print("Average Grades per Subject:")
    print(avg_grade_df.to_string(index=False))

    # Plot bar chart
    plt.figure(figsize=(8,5))
    plt.bar(avg_grade_df["subject"], avg_grade_df["grade"], color='skyblue')
    plt.title("Average Grades per Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Grade")
    plt.ylim(0, 100)
    plt.show()
