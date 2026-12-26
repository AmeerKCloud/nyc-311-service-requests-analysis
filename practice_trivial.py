# In this file, i just practice expendable code, no major note taking here.

import pandas as pd

# TODO: #1: Convert CSV file into pandas DataFrame table.
df = pd.read_csv("new_311.csv")

# TODO: #2: Convert one column of DataFrame table into a pandas Series.
complaint_list = df.complaint_type
# print(complaint_list)

# TODO: #3: Acquire an entire row containing the value on the right of == sign:
row_house_of_worship_noise_complaint = df[df.complaint_type == "Noise - House of Worship"]
# print(row_house_of_worship_noise_complaint)

# TODO: #4: Aquire and print the agency name in the row with the complaint "Noise - House of Worship":
agency_name = row_house_of_worship_noise_complaint.agency
print(agency_name)

# TODO: #5: Create a dictionary using the data from 311 CSV, then create a new DataFrame from that dict, then create a new CSV from that data:


# print(df.index)                     #⬅️ Provides only the first & last index number of rows in table.
# print(df.columns)                       #⬅️ Provides all column headings/titles.





# saved to github...






