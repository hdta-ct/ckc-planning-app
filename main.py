import pandas as pd

FILE_NAME = 'ldt.xls'
SHEET_NAME  = 'Sheet1'

COURSE_INDEX = 0
COURSE_NAME = 'CAO ĐẲNG 2022'

df = pd.read_excel(FILE_NAME, sheet_name=SHEET_NAME, header=None)

course_start_row = df[df[COURSE_INDEX] == COURSE_NAME].index[0]

header_row = df.iloc[course_start_row, 4 : ].values  # Week index (ex: 1, 2, 3, ...)
data_rows = df.iloc[course_start_row + 1 :, :].reset_index(drop=True)

target_row = data_rows[(data_rows[2] == 'CĐ CK') & (data_rows[3] == '23A')]
print(target_row.iloc[0,26])
