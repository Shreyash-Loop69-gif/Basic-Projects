import openpyxl
import os
import pyfiglet
from termcolor import colored
from rich.console import Console
Console=Console()



# ---------------------------------------------------------
# CREATE EXCEL FILE IF IT DOES NOT EXIST
# ---------------------------------------------------------

file_name="Bank_Records.xlsx"
bank_name= pyfiglet.figlet_format("PY BANK")
print(colored(bank_name, "red"))


def create_excel_file():
    wb = openpyxl.Workbook()
    sheet=wb.active
    sheet.title="Bank Records"
    headers=["Account No","Name","PIN", "Transaction ID","Transaction Type","Amount","Previous Balance","Current Balance","Date-Time"]

    sheet.append(headers)

    wb.save(file_name)
    wb.close






create_excel_file()