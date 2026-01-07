import mysql.connector
import datetime

mydb = mysql.connector.connect(
  host="localhost",
  user="newclass",
  password="lpixm8IQih]L)KIk",
  database="newclass"
)
print(mydb)

def AddLogToDB(x):
    # print("Ok")
    now = datetime.datetime.now()
    mycursor = mydb.cursor()
    sql = "insert into reportdata (option, dateandtime) values (%s, %s)"
    val = (x , now)
    mycursor.execute(sql, val)
    mydb.commit()


def option1():
    AddLogToDB("option1")
    print("Option 1: do first task")

def option2():
    AddLogToDB("option2")
    print("Option 2: do second task")

def option3():
    AddLogToDB("option3")
    print("Option 3: do third task")

def option4():
    AddLogToDB("option4")
    print("Option 4: do fourth task")

while True:  # infinite loop
    print("\n----- Main Menu -----")
    print("1 - First task")
    print("2 - Second task")
    print("3 - Third task")
    print("4 - Fourth task")
    print("5 - Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        option1()
    elif choice == "2":
        option2()
    elif choice == "3":
        option3()
    elif choice == "4":
        option4()
    elif choice == "5":
        print("Exiting program...")
        break  # exit the loop and end program
    else:
        print("Invalid option, please try again.")
