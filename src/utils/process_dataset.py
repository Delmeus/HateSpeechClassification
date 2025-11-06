import pandas as pd

data = pd.read_csv("../../datasets/labeled_data.csv")

print(data["class"].value_counts())