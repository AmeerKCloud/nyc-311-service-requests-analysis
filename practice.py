import pandas as pd

# IMPORTANT: 2 important concepts in pandas: DataFrame & Series.

# TODO: #1: Convert CSV file into pandas DataFrame table.
data_frame = pd.read_csv("2024_brooklyn_nyc_311_complaints.csv")      #⬅️ How you create a DataFrame object.
# print(type(data_frame))                                               #⬅️ Prints that this type is a pandas DataFrame object. DataFrame = entire CSV table.


# TODO: #2: Convert onw column of DataFrame table into a pandas Series.
# series = data_frame["agency"]   #⬅️ How you create a Series object: provide title of column as a str in square brackets, pandas will access entire data in that column excpt title.
# print(type(series))             #⬅️ Prints that this type is a pandas Series object. Series = a single column in CSV table. Series is equivalent to python list.

# for item in series:             #⬅️ Like a python list, you can iterate through each data cell in that column.
#     print(item)

# data_frame["agency"]              #⬅️ This way of creating a Series treats a dataframe like a dictionary, ie square brackets containing name of the key who's values u want.
# data_frame.agency                 #⬅️ This way of creating a Series treats a dataframe like an object, ie attribute name (ie, column title) of the value u want.

# data_dict = data.to_dict()                #⬅️ .to_dict() Converts entire dataframe into a python dict, with title of each column as a key & rest of the column data as values.
# print(data_dict)

x_coor_series_column = data_frame.x_coordinate_state_plane

# x_coor_list = x_coor_series_column.to_list()                #⬅️ .to_list() Converts that column into a python list.
# print("\n"*10)
# print("Buffering...")

# average = x_coor_series_column.mean()                              #⬅️ .mean() method is configured to automatically skip NaN cells.
# print(f"This is average 2: {average}")

# print(x_coor_series_column.max())                         #⬅️ .max() returns the maximum numerical value from a Series/list of integers/ numerical values.

# for item in x_coor_list:
#     if pd.isna(item):                            #⬅️ .isna() method checks for missing (empty) values & returns True for each missing value, False for each one that has data. 
#         print(item)

# print(x_coor_list[x_coor_list.isna()])      #⬅️ pandas shortcut (no loop needed). Shows only the rows where the value is missing, along with their row numbers.

# TODO: #3: Acquire an entire row containing the value on the right of == sign:
# print(data_frame[data_frame["agency"] == "NYPD"])     #⬅️ Translation: in this dataframe[in this dataframes column["column title"] == access the entire row containing this value within that column]

# print(data_frame[data_frame["x_coordinate_state_plane"] == x_coor_series_column.max()])  #⬅️ Prints any & all rows containing the max numerical value under the 'x_coordinate_state_plane' column.   

# TODO: #4: Aquire and print the agency name in the row with the maximum x coordinate num of the column containing all x coordinates:
# x_highest_axis_row = data_frame[data_frame.x_coordinate_state_plane == x_coor_series_column.max()]
# print(x_highest_axis_row.agency)


# TODO: #5: Create a dictionary using the data from 311 CSV, then create a new DataFrame from that dict, then create a new CSV from that data:

# old_data_dict = data_frame.to_dict()
# new_data_dict = {}

# for key in old_data_dict:
#     new_list = data_frame[key].to_list()    #⬅️ Bcuz the value of 'key' is a string by default, i cannot use the attribute technique to access dataframe columns/Series. Must use brackets like in dicts.
#     new_data_dict[key] = new_list[:5]       #⬅️ Only include upto 5 rows from each column.

# new_data_frame = pd.DataFrame(new_data_dict)

# new_data_frame.to_csv("new_311.csv")            #⬅️ This new CSV only contains 5 rows per column.


#⬇️ Claude's version using only pandas (more simple & effecient than mine):
data_frame.head(5).to_csv("new_311.csv")


#  saved to github..
