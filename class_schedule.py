

import pandas as pd
import numpy as np

FILE_NAME = "K24_HK1.2526_11082025.xls"
CLASS = "CĐ CNTT 24F"
SESSION_MORNING = "Sáng"
SESSION_AFTERNOON = "Chiều"
SHEET_NAME = "CĐ"

df = pd.read_excel(FILE_NAME, sheet_name=SHEET_NAME, header=None)
schedule_start_row = 1
schedule_start_col = 0
class_index = 0
session_index = 1

class_row = df.iloc[schedule_start_row:, schedule_start_col:].values
session_row = df.iloc[schedule_start_row + 1, schedule_start_col:].values
data_rows = df.iloc[schedule_start_row + 6 :, schedule_start_col:].reset_index(drop=True)

col_indices = np.where((class_row[class_index] == CLASS) & (class_row[session_index] == SESSION_MORNING))[0]

if col_indices.size > 0:
    target_col = class_row[:, np.concatenate(([0], [1], col_indices))]
else:
    target_col = None
print("Target Column:", target_col)

if target_col is not None:
    output_df = pd.DataFrame(target_col)
    output_df.to_excel("target_col_output.xlsx", index=False, header=False)