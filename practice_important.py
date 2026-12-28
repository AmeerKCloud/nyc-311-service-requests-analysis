# This file contains some important notes and conceptual practices.

import pandas as pd

# IMPORTANT: 2 important concepts in pandas: DataFrame & Series.
# - Series = a single column within the table.
# - DataFrame = the entire table of data.

# TODO: #1: Convert CSV file into pandas DataFrame table.
df = pd.read_csv("2024_brooklyn_nyc_311_complaints.csv")        #⬅️ How you create a DataFrame object. 'df' is industry naming convention for DataFram object.
# print(type(df))                                               #⬅️ Prints that this type is a pandas DataFrame object. DataFrame = entire CSV table.


# TODO: #2: Convert one column of DataFrame table into a pandas Series.
# series = df["agency"]   #⬅️ How you create a Series object: provide title of column as a str in square brackets, pandas will access entire data in that column excpt title.
# series = df.agency      #⬅️ 2nd way to create Series object: its optional & you can chooese either method.
# print(type(series))             #⬅️ Prints that this type is a pandas Series object. Series = a single column in CSV table. Series is equivalent to python list.

# for item in series:             #⬅️ Like a python list, you can iterate through each data cell in that column.
#     print(item)

# df["agency"]              #⬅️ This way of creating a Series treats a dataframe like a dictionary, ie square brackets containing name of the key who's values u want.
# df.agency                 #⬅️ This way of creating a Series treats a dataframe like an object, ie attribute name (ie, column title) of the value u want.

# data_dict = data.to_dict()                #⬅️ .to_dict() Converts entire dataframe into a python dict, with title of each column as a key & rest of the column data as values.
# print(data_dict)

x_coor_series_column = df.x_coordinate_state_plane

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

# TODO: #3: Acquire & print an entire row containing the value on the right of == sign:
all_rows_with_nypd = df[df["agency"] == "NYPD"]     #⬅️ Returns every row in DataFrame containing 'NYPD' in the agency column.
# print(all_rows_with_nypd)     #⬅️ Translation: in this dataframe[in this dataframes column["column title"] == access the entire row containing this value within that column]

# print(df[df["x_coordinate_state_plane"] == x_coor_series_column.max()])  #⬅️ Prints any & all rows containing the max numerical value under the 'x_coordinate_state_plane' column.   

# TODO: #4: Aquire and print the agency name in the row with the maximum x coordinate num of the column containing all x coordinates:
x_highest_axis_row = df[df.x_coordinate_state_plane == x_coor_series_column.max()]
# print(x_highest_axis_row.agency)


# TODO: #5: Create a dictionary using the data from 311 CSV, then create a new DataFrame from that dict, then create a new CSV from that data:

# old_data_dict = df.to_dict()          #⬅️ Converts the ENTIRE table into a dict. Only used to get the column names (wasteful on a 67 MB file).
# new_data_dict = {}                            #⬅️ Empty dict to collect the trimmed columns.

# for key in old_data_dict:                     #⬅️ Loops through every column name, one column at a time.
#     new_list = df[key].to_list()      #⬅️ Converts that one column (a Series) into a Python list.
#     new_data_dict[key] = new_list[:5]         #⬅️ Keeps only the first 5 items of that column.

# new_data_frame = pd.DataFrame(new_data_dict)  #⬅️ Rebuilds a DataFrame from the trimmed lists.

# new_data_frame.to_csv("new_311.csv")          #⬅️ Saves the DataFrame to a CSV file.


#⬇️ Claude's version using only pandas (more simple & effecient than mine):
# df.head(5).to_csv("new_311.csv")


# ______  NOTE: Explanation of TODO: #5, Claude's solution (1 line, no loop) ______

#⬅️ STEP 1: df.head(5) returns a new DataFrame with the first 5 rows of EVERY column at once.
#⬅️         This one call replaces everything from to_dict() down to pd.DataFrame().
#⬅️ STEP 2: .to_csv("new_311.csv") saves it. Same as the original last line.
#⬅️         It can be chained directly because head(5) returns a DataFrame, which has a .to_csv() method.


# ===== WHAT EACH ORIGINAL LINE BECOMES =====

# to_dict()                  -> not needed, head() already knows the columns.
# new_data_dict = {}         -> not needed.
# for key in old_data_dict   -> not needed, head() works on all columns at once.
# df[key].to_list()  -> not needed, no list conversion required.
# new_list[:5]               -> this is what head(5) does.
# pd.DataFrame(new_data_dict)-> not needed, head() already returns a DataFrame.
# .to_csv(...)               -> unchanged.


# ===== KEY DIFFERENCES =====

# Lines of code:   8 (original) vs 1 (pandas).
# Loop:            yes, one pass per column (original) vs none (pandas).
# Whole-table copy into a dict: yes (original) vs no (pandas).
# Output file:     practically identical. Both write the row numbers (0-4) as an extra first column.
#                  To leave that column out, use index=False.


# ===== OPTIONAL VARIATIONS =====

# df.head(5).to_csv("new_311.csv", index=False)   #⬅️ Saves without the row-number column.
# df.tail(5)                                      #⬅️ Last 5 rows instead of the first 5.
# df.iloc[:5]                                     #⬅️ Also the first 5 rows, using list-style slicing.
# df.sample(5)                                    #⬅️ 5 random rows (often more representative).


# ===== TAKEAWAY =====

# In pandas, one method on the whole table usually replaces a for loop over columns.
# If you are looping over columns/rows and converting to lists or dicts, look for a built-in method first.






# TODO: #6: MINI PROJECT: Collect the data of which agency recieved the most complaints & create a new CSV showing this:
# - Determining how many agencies there are. ✅
# - Obtain the abbreviation column of all agencies & only collect within a list the 1st occurance of each abbreviation. ✅
# - Obtain the agency name column of all agencies & only collect within a list the 1st occurance of each agency name. ✅
# - Collect into a list the # of rows containing the abbreviation of each particular agency. This indicates the # of complaints per agency. ✅
# - Add all of this data to a dict. ✅
# - Convert dict into a DataFrame ✅
# - Convert this new DataFrame into a .csv file. ✅

all_agencies_abbrev_series = df.agency                #⬅️ Series containing abbreviations of all agencies.
all_agencies_full_name_series = df.agency_name        #⬅️ Series containing full names of all agencies.
all_agencies_abbrev_list = []
all_agencies_name_list = []
count = []

for agency in all_agencies_abbrev_series:
    if agency not in all_agencies_abbrev_list:
        all_agencies_abbrev_list.append(agency)

for agency in all_agencies_full_name_series:
    if agency not in all_agencies_name_list:
        all_agencies_name_list.append(agency)

for agency_abbrev in all_agencies_abbrev_list:
    count.append(len(df[df.agency == agency_abbrev]))       #⬅️ Collects all rows in DataFrame's 'agency' column containing that agency's abbreviation.

data_dict = {
    "agency" : all_agencies_abbrev_list,
    "agency_name" : all_agencies_name_list,
    "count" : count,
}

new_data_frame = pd.DataFrame(data_dict)
new_data_frame.to_csv("agency_complaint_count.csv")



#  saved to github....
