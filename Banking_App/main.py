import openpyxl
import os
import pyfiglet
import uuid
import time
from datetime import datetime
from rich.progress import track
from termcolor import colored
from rich.console import Console
from rich.progress import track
Console=Console()
from pwinput import pwinput

rupees="₹"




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
    Console.print(f"[bold red]Invalid {error} Try again [/bold red]")

#========================================================
# Current Date and Time 
#========================================================
def cur_dati():
     now = datetime.now()
# Convert datetime to string (strftime)
     formatted = now.strftime("%Y-%m-%d %H:%M:%S")
     return formatted



#=========================================================
# Progress Bar 3 Sec
#=========================================================
 

def progress_bar(val=1):
    for _ in track(range(val), description="Processing..."):
        time.sleep(1)

#==========================================================
# Create Account
#==========================================================

def create_account():

    Console.print(" \n [bold yellow]Create Account [/bold yellow]")
    name=input("Enter Your Name : ")
    acc_nr=input(f"Enter Account No : ")

    if not acc_nr.isdigit():
         err_msg("Accounr Number") 
         return
    if acc_nr=="exists":
        pass

    pinx=pwinput("Enter A Pin : " , mask="*")
    if len(pinx)>4 or not pinx.isdigit():
        err_msg("PIN")

    try:
        amount=float(input(f"Enter Your Balance :{rupees}"))
        if amount<0:
            err_msg("Opening Balance")
            return
    except ValueError:
        err_msg("Value Entered")
        return
    transaction_id=str(uuid.uuid4())[:8]
    status="Opening"
    dt=cur_dati()


    wb=openpyxl.load_workbook(file_name)
    sheet=wb.active
    sheet.append([acc_nr,name,pinx,transaction_id,status,amount,0,amount,dt])
    wb.save(file_name)
    wb.close()

    progress_bar(5)
    print()

    Console.print("[bold yellow] Account Created Succesfully")

 #=============================================
 # Login 
 #=============================================

def login():
    Console.print("[bold yellow] Login [/bold yellow]")
    acc_nr=input("Enter Account Number : ")
    pinx=pwinput("Enter A Pin : " , mask="*")
    wb=openpyxl.load_workbook(file_name)
    sheet=wb.active
    for row in sheet.iter_rows(min_row=2,max_col=3,values_only=True):
       if (row[0])==acc_nr and (row[-1]==pinx):
           user_name=row[1]
           progress_bar(5)
           print()
           Console.print("\n[bold green]LOGIN SUCCESSFULL [/bold green]\n")
           Console.print(f"\nWelcome [bold cyan] {user_name} [/bold cyan] \n ")
           print()
           sub_menu(acc_nr)
           break
    else:
           progress_bar(5)

           err_msg("User")
           wb.close()
  
    

#=========================================================
# Check Balance 
#=========================================================
def check_bala(acc_nr):
      wb=openpyxl.load_workbook(file_name)
      sheet=wb.active
      for row in sheet.iter_rows(min_row=2,values_only=True):
        if (row[0]==acc_nr):
            amount=row[7]

            Console.print(f"[bold magenta]Your Amount Is : {rupees}{amount} [bold magenta]")
            print()


#==========================================================
# SUB MENU 
#==========================================================
def sub_menu(acc_nr):
    while True:
        Console.print("""BANKING OPTIONS
        1. Check Balance
        2. Deposit Money
        3. Withdraw Money
        4. Transaction History
        5. Logout
        """)
        choice = input("Enter Choice : ")

        if choice == "1":
            check_bala(acc_nr)
        elif choice == "2":
            dep_money(acc_nr)
        elif choice == "3":
            pass
        elif choice == "4":
            pass
        elif choice == "5":
            break
        else:
            err_msg("CHOICE")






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
        if choice=="1":
            create_account()
        elif choice== "2":
            login()
        elif choice=="3":
            break

        else:
            err_msg(" Number")
