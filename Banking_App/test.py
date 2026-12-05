'''from rich.console import Console

console = Console()

console.print("[bold violet] Avishkar Loves Girls ")'''

'''from pyfiglet   import figlet_format

print(figlet_format("AVISHKAR LOVES GIRLS"))


import pyfiglet
from termcolor import colored


from rich.console import Console
Console=Console()






bank_name= pyfiglet.figlet_format("PY BANK")
print(colored(bank_name, "cyan"))





import emoji

print(emoji.emojize(":smile:"))
print(emoji.emojize(":credit_card:"))
print(emoji.emojize(":money_bag:"))
  
  
Console.print("[bold cyan] Excel Database Succesfully Created")
# Define color codes
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# Leave RESET off the end so the user's typing stays yellow
name = input(f"{CYAN}Enter your name: {YELLOW}")


import getpass
from getpass import getpass

pin= getpass("Enter A name :")

print(pin)


from pwinput import pwinput

pinx=pwinput("Enter A Pin : " , mask="*")

print(pinx)


import time
from rich.progress import track

for step in track(range(10), description="Processing..."):
    time.sleep(0.1)  # Simulate work

import uuid

my_uuid = uuid.uuid4()

print(uuid)
print(str(uuid.uuid4())[:8])



def progress_bar(val=1):
    for step in track(val, description="Processing..."):
     time.sleep(0.01)
progress_bar()'''



from datetime import datetime

now = datetime.now()
# Convert datetime to string (strftime)
formatted = now.strftime("%Y-%m-%d %H:%M:%S")  # e.g., "2026-12-04 16:30:00"

# Parse string to datetime (strptime)
parsed = datetime.strptime("2026-12-04", "%Y-%m-%d")


print(parsed)
print(formatted)
