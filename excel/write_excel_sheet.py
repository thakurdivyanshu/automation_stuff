import openpyxl
import subprocess 
workbook=openpyxl.Workbook()

curr_sheet=workbook.active
curr_sheet.title='first_sheet'
columns=[i for i in range(1,11)]
rows=[i for i in range(1,11)]

for col in columns:
    for row in rows:
        # curr_sheet[f"{col}{row}"]=f"{col}{row}"
        cell=curr_sheet.cell(row=row,column=col)
        cell.value=f"{col}{row}"

file_path = 'excel/sample.xlsx'
workbook.save(file_path)

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

wb = Workbook()
sheet = wb.active

cell = sheet['A1']
cell.value = "Styled Cell"

# Apply styles
cell.font = Font(name='Arial', size=12, bold=True, color='0000FF')
cell.alignment = Alignment(horizontal='center', vertical='center')
cell.fill = PatternFill(fill_type='solid', start_color='DDFFDD')
thin = Side(border_style="thin", color="000000")
cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)

# Adjust column width
sheet.column_dimensions['A'].width = 20

wb.save("styled_example.xlsx")

 

# Automatically open the file on macOS
subprocess.run(['open', file_path])
