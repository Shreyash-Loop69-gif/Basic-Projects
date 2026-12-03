import openpyxl
import os
import pyfiglet
import uuid
import time
from rich.progress import track
from termcolor import colored
from rich.console import Console
from rich.progress import track
Console=Console()
from pwinput import pwinput

CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"



# ---------------------------------------------------------
# CREATE EXCEL FILE IF IT DOES NOT EXIST
# ---------------------------------------------------------

file_name="Bank_Records.xlsx"
bank_name= pyfiglet.figlet_format("PY BANK")

#==========================================================
# Excel Creation function
#==========================================================

def create_excel_file():
    if not os.path.exists(file_name):
        wb = openpyxl.Workbook()
        sheet=wb.active
        sheet.title="Bank Records"
        headers=["Account No","Name","PIN", "Transaction ID","Transaction Type","Amount","Previous Balance","Current Balance","Date-Time"]

        sheet.append(headers)

        wb.save(file_name)
        wb.close
        Console.print("[bold cyan] Excel Database Succesfully Created")
#==========================================================
# Error Message
#==========================================================
def err_msg(error):
    Console.print(f"[bold red] Invalid {error} Try again [/bold red]")

#=========================================================
# Progress Bar 3 Sec
#=========================================================



def progress_bar(val=1):
    for step in track(val, description="Processing..."):
     time.sleep(0.01)

#==========================================================
# Create Account
#==========================================================

def create_account():
    Console.print(" \n [bold yellow]Create Account [/bold yellow]")
    name=input("Enter Your Name : ")
    acc_nr=input(f"Enter Account No : {YELLOW}")

    if not acc_nr.isdigit():
         err_msg("Accounr Number") 
         return
    if acc_nr=="exists":
        pass

    pinx=pwinput("Enter A Pin : " , mask="*")
    if len(pinx)>4 or not pinx.isdigit():
        err_msg("PIN")

    try:
        opening_bal=float(input("Enter Your Balance : "))
        if opening_bal<0:
            err_msg("Opening Balance")
            return
    except ValueError:
        err_msg("Value Entered")
        return
    transaction_id=str(uuid.uuid4())[:8]
    






if __name__== "__main__":
    create_excel_file()
    while True :
        print(colored(bank_name, "red"))
        print()
        Console.print("[bold cyan]Welcome To Python Banking System [/bold cyan]")
        print("""1. Create Account
2. Login
3. Exit""")
        print()

        choice=Console.input(" [bold yellow]Enter Your Choice : ")
        if choice== "3":
            break
        elif choice=="1":
            create_account()
