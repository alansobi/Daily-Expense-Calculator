import os

###############################################################

def new_user():
    file_1 = open("user_data.txt", "r")
    file=open("user_data.txt", "w")

    print("welcome to expense calculator.\nTo get started answer the following questions,")

    username = input("enter your username: ")
    password = input("enetr the password: ")
    salary = input_optimizer(input("what is your monthly salary?: "),"float")
    safe_dl= input_optimizer(input("set a daily safe limit for your expenses: "),"float")

    checker(username,password,salary,safe_dl)


def old_user():
    print("--------------------------------------------------------------\n")
    print("welcome to expense calculator!\n")
    print("1. calculate today's expense\n2. edit user info\n3. exit\n")
    print("--------------------------------------------------------------")

    x =input("with which you want to proceed ?:")
    k=input_optimizer(x,"int")

    if k == 1:
        calculator()
    elif k == 2:
        edit_data()
    elif k == 3:
        print("thanks for using the program")
        exit()
    else:
        print("invalid input,start over...")
        old_user()
    return


 ##################################################################


def checker(username,password,salary,safe_dl):
    if salary>(safe_dl*31):
        save_info(username,password,salary,safe_dl)
    else:
        print("\n_______________ WARNING_____________\n this might be a bad choice, \nmonthly expense is equal or more than salary.")
        choice = input_optimizer(input("\ndo you want to proceed? Y=1 / N=0 : "), "int")
        if choice == 0:
            safe_dl = input_optimizer(input("set a daily safe limit for your expenses: "), "float")
            save_info(username,password,salary,safe_dl)
        else:
            save_info(username,password,salary,safe_dl)
    return

def save_info(username,password,salary,safe_dl):
    file = open("user_data.txt", "w")
    file.write(f"{username}?{password}#{salary}*{safe_dl}")
    print("user updated...")
    exit()

def login(username,password):
    file = open("user_data.txt", "r")
    data=file.read()

    file.seek(0)
    i1=data.find("?")
    file.seek(0)
    i2=data.find("#")

    org_username=data[:i1]
    org_password=data[i1+1:i2]
    if  username==org_username and password==org_password:
        print("login successful")
        old_user()
    else:
        print("invalid credentials")
        exit()


def input_optimizer(value,data_type):
    if value=="":
        value=0

    while True:
        try:
            if data_type=="float":
                return float(value)
            else:
                return int(float(value))
        except ValueError:
            print("invalid input, start over...")
            exit()

def warning(value):
    file.seek(0)
    info=file.read()
    pos=info.find("*")
    r_pos=pos+1
    sdl=float(info[r_pos:])
    if sdl<value:
        print("------WARNING------\n today's expense exceeded the daily safe limit")
    return


################################################################

def calculator():
    print("--------------------------------------------------------------\n\nfor the following catogaries enter the total spend.")
    a = input_optimizer(input("Food          : "),"float")
    b = input_optimizer(input("Transport     : "),"float")
    c = input_optimizer(input("Shopping      : "),"float")
    d = input_optimizer(input("Medical       : "),"float")
    e = input_optimizer(input("Entertainment : "),"float")
    f = input_optimizer(input("Travel        : "),"float")
    g = input_optimizer(input("Savings       : "),"float")
    h = input_optimizer(input("Others        : "),"float")

    total_spend = float(a + b + c + d + e + f + g + h)
    warning(total_spend)
    print(f"total todays expense is:{total_spend}")
    exit()

def edit_data():
    print("enter the data for editing,")

    username=input("enter your username: ")
    password=input("enetr the password: ")
    salary = float(input("what is your monthly salary?: "))
    safe_dl = float(input("set a daily safe limit for your expenses: "))

    checker(username,password,salary,safe_dl)

#############################################


if os.path.exists("user_data.txt"):
    file=open("user_data.txt","r")
    data=file.read()
    if data=="":
        new_user()
    else:
        username=input("enter username: ")
        password=input("enter password: ")
        login(username,password)
else:
    new_user()
