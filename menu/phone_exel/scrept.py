import openpyxl

from menu.models import critics_and_suggestions


def exel():
    phone_numbers = critics_and_suggestions.objects.values_list('phone_number', flat=True)
    # Create a new workbook and add a worksheet
    workbook = openpyxl.Workbook()
    worksheet = workbook.active

    # Write phone numbers to the worksheet
    for idx, phone_number in enumerate(phone_numbers, start=1):
        worksheet.cell(row=idx, column=1, value=phone_number)

    # Save the workbook as an Excel file
    excel_file_path = 'menu/phone_exel/phone_numbers.xlsx'
    workbook.save(excel_file_path)
