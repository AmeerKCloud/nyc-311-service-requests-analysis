import pandas as pd

data = pd.read_csv("2024_brooklyn_nyc_311_complaints.csv")
print(type(data))                                               #⬅️ Prints that this type is a pandas DataFrame object. DataFrame = entire CSV table.

print(type(data["agency"]))             #⬅️ Prints that this type is a pandas Series object. Series = a single column in CSV table.

# data_dict = data.to_dict()                #⬅️ Converts entire dataframe into a python dictionary.
# print(data_dict)

# temp_list = data["x_coordinate_state_plane"].to_list()
# print("\n"*10)
# print("Buffering...")
# print(data["x_coordinate_state_plane"].max())