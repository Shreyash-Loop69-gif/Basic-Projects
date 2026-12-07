import colorama 
from colorama import Fore, Back, Style,init
import phonenumbers
import requests
from phonenumbers import geocoder, carrier, timezone
from datetime import datetime
import requests



def menu():
    init(autoreset=True)

    print(Fore.CYAN + '''
╔══════════════════════════════════════════════╗
║                                              ║
║       📚  LIBRARY MANAGEMENT SYSTEM  📚      ║
║                                              ║
╚══════════════════════════════════════════════╝
''')

    print(Fore.GREEN + '''1. Add Book
2. View Books
3. Search Book
4. Register User
5. Issue Book
6. Exit''')
def read_book():
    """This is a function to merely read contents iof a file  """
    try:
        with open("book_Data.txt", "r+") as f:
            book_data = f.readlines()
        return book_data
        
    except FileNotFoundError:    
        book_data = []
        return book_data

    
def view_book():
    book_data = read_book()

    if len(book_data) == 0:
        print(Fore.RED + "There is no Book in DataBase to View")
    else:
        for i in book_data:
            if i.strip() == "":
                continue

            i = i.replace("\n", "")
            i = i.split(",")

            print(Fore.CYAN + f"Book Id : {i[0]} Book Name : {i[1]} Book_Quantity : {i[2]} Book Author : {i[3]}")



def fetch_author(book_name):

    url = "https://openlibrary.org/search.json"

    params = {
        "title": book_name,
        "limit": 5
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:

            book_data = response.json()

            if book_data["docs"]:

                for i in book_data["docs"]:

                    authors = i.get("author_name", [])

                    if authors:
                        print(Fore.GREEN + "Book Found!")
                        return authors[0]

            print(Fore.RED + "Author Not Found")
            return None

        else:
            print(Fore.RED + "API Error :", response.status_code)
            return None

    except requests.exceptions.RequestException:
        print(Fore.RED + "Internet Connection Error")
        return None


           

def add_book():
    '''This is add Book Function Which Takes  Book_Id,Book_Name,Book_Author,Book_Quantity,  '''
    book_data=read_book()
    print(Fore.GREEN + "---- ADD BOOK ----")

    book_name=input("Enter Book Name : ").capitalize()
    for i in book_data:
        if book_name in i:
            print(Fore.GREEN+ "BOOK ALREADY EXICTED")
            print(Fore.RED+  "TERMINATING PROGRAM")
            return 
    book_id = sum(1 for i in book_data if i.strip()) + 1    
    '''while True:
           book_id=input("Enter Book ID : ")1
           if book_id.isdigit():
               book_id=int(book_id)
               break
           else:'''
    error_message=Fore.RED+"  Invalid Quantity Enter  \n  Please Enter Valid Value "
    book_author = fetch_author(book_name)

    if book_author is None:
     print(Fore.RED + "Please Enter Author Name Manually")
     book_author = input("Enter Book Author Name : ")

     print(Fore.GREEN + "Book Author : ", book_author)
     print(Fore.GREEN + "Book ID :: ", book_id)


    while True:
        book_quantity = input("Enter Quantity :").strip()
        if book_quantity.isdigit() :
            if int(book_quantity) > 0:
                break
            else:
                print(error_message)    
        else:
            print(error_message)
    print(Fore.GREEN + f'{"  Book Added Succesfully" : ^100}') 

    with open ("Book_Data.txt","a") as f:

        f.write(f"{book_id} , {book_name} , {book_quantity} , {book_author} \n ")

def search_book(param):
    book_data = read_book()

    if len(book_data) == 0:
        print(Fore.RED + "There is no Book in DataBase to Search")
    else:
        for i in book_data:
            if i.strip() == "":
                continue

            i = i.replace("\n", "")
            i = i.split(",")

            if len(i) < 4:
                continue
            
            

            if param.isdigit():
                if i[0].strip() == param:
                    print(Fore.CYAN + f"Book Id : {i[0]} Book Name : {i[1]} Book Author : {i[3]} Book_Quantity : {i[2]}")
                    return i
            else:
                if i[1].strip().lower() == param.lower():
                    print(Fore.CYAN + f"Book Id : {i[0]} Book Name : {i[1]} Book Author : {i[3]} Book_Quantity : {i[2]}")
                    return i

        print(Fore.RED + "Book Not Found")

def register_user():
    try:
        with open("User_data.txt", "r") as f:
            user_data = f.readlines()
    except FileNotFoundError:
        user_data = []

    print(Fore.GREEN + "---Welcome To Registration Portal---")
    print()

    user_name = input("Enter Your Name : ").lower()
    mobile_num = input("Enter Your Mobile Num : ")

    if mobile_num.isdigit():
        if len(mobile_num) == 10:

            user_id = sum(1 for i in user_data if i.strip()) + 1

            try:
                with open("User_data.txt", "a") as f:
                    f.write(f"{user_id}, {user_name}, +91{mobile_num}\n")

                print(Fore.GREEN + "User Registered Successfully!")
                print(Fore.CYAN + f"User ID : {user_id}")
                print(Fore.CYAN + f"User Mobile Num : {Fore.RED}+91{mobile_num}")

            except Exception as e:
                print("Error:", e)

        else:
            print(Fore.RED + "Type Valid 10 Digits Number")

    else:
        print(Fore.RED + "Number Contains Digits Only")


def read_user():
    try:
        with open("User_data.txt", "r") as f:
            user_data = f.readlines()
        return user_data

    except FileNotFoundError:
        return []



def issue_book():

    user_data = read_user()

    user_id = input("Enter Your User Id : ")

    found = False

    for i in user_data:

        data = i.strip().split(",")

        if user_id == data[0].strip():

            print(Fore.CYAN + "User Name :", data[1])
            print(Fore.CYAN + "User ID :", data[0])

            found = True
            break

    if not found:
        print(Fore.RED + "Register Yourself For Process")
        return

    x = input("Enter a Book Id or Book Name : ")

    book_details = search_book(x)

    if book_details is None:
        return

    quantity = input("Enter Your Quantity : ")
    book_data = read_book()
    updated_data = []

    for i in book_data:

        if i.strip() == "":
            continue

        i = i.replace("\n", "")
        i = i.split(",")

        Book_Quantity = i[2].strip()
        Book_Id = i[0].strip()

        if Book_Id == str(book_details[0]).strip():

            if int(quantity) > int(Book_Quantity):
                print(Fore.RED + "Not Available Quantity")
                return

            else:

                data = i
                data[2] = str(int(Book_Quantity) - int(quantity))

                print(
                    Fore.CYAN +
                    f"For the User : {user_id}, book : {book_details[1]} "
                    f"has been issued on : {datetime.now().strftime('%d-%m-%Y')} "
                    f"Time : {datetime.now().strftime('%I:%M %p')}"
                )

        updated_data.append(",".join(i) + "\n")

    with open("Book_Data.txt", "w") as f:
        f.writelines(updated_data)



        





if __name__=="__main__":
 while True:
   menu()
   choice=input("Enter Your Choice Between 1 To 6 : ")
   if choice=="1":
      add_book()

   elif choice=="2":
       view_book()
  
   elif choice=="3":
      var=input("Enter Book Id or Book Name : ")
      search_book(var)
      
   elif choice=="4":
     
     register_user()
   elif choice=="5":
         issue_book()
   elif choice=="6":
         print(Fore.RED +"THANKS FOR USING " )
         break
   else:
       print(Fore.RED + Style.BRIGHT + "-----Invalid Choice------")




   
          