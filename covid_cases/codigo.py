import pandas as pd

df = pd.read_csv("us-counties_2.csv")
total = df.loc[df["date"] == "2020-02-08", "cases"].sum()
print(f"FIAP{{{total}}}")
