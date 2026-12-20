import pandas as pd

data = pd.read_csv("2024_brooklyn_nyc_311_complaints.csv")
# print(data)

data_dict = data.to_dict()
print(data_dict)