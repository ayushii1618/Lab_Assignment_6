# Ques2.py
import pandas as pd
import requests
from io import StringIO

def load_ipl_table():
    url = "https://en.wikipedia.org/wiki/Indian_Premier_League"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    # Wrap response.text in StringIO to avoid FutureWarning
    tables = pd.read_html(StringIO(response.text))

    # Find the table with "Team" and "Captain"
    for tbl in tables:
        cols = [str(c).lower() for c in tbl.columns]
        if "team" in cols and "captain" in cols:
            return tbl

    raise ValueError("No IPL table with Team & Captain found.")

if __name__ == "__main__":
    df = load_ipl_table()
    df.columns = [str(c).strip() for c in df.columns]

    # Use "Debut" column to filter teams before 2010
    if "Debut" in df.columns:
        df["Debut"] = pd.to_numeric(df["Debut"], errors="coerce")
        df = df[df["Debut"] < 2010]

    # Sort alphabetically
    df_sorted = df.sort_values(by="Team")

    print("Filtered and Sorted IPL Teams (Debut before 2010):")
    print(df_sorted.to_string(index=False))
