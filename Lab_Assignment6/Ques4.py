# Ques4.py
import pandas as pd
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["employeeDB"]
col = db["employees"]

# Load collection into Pandas DataFrame
docs = list(col.find({}))
if not docs:
    print("No employee records found in the collection.")
else:
    df = pd.DataFrame(docs)

    # Compute average salary per department
    avg_salary_df = df.groupby("department")["salary"].mean().reset_index()

    # Sort descending by average salary
    avg_salary_df = avg_salary_df.sort_values(by="salary", ascending=False)

    print("Average Salary per Department (Descending):")
    print(avg_salary_df.to_string(index=False))
