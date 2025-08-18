FILE_NAME, sheet_name=SHEET_NAME, header=None)
course_start_row = df[df[SCHEDULE_INDEX] == SCHEDULE_NAME].index[0]

print(course_start_