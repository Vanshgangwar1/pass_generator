import random 
def generate_pass(l=12):
    # generate a random password of length L or view password for an app
    task=input("do you want to generate a new password or view existing password : ")
    if(task.lower()=="view"):
        app_name=input("enter app name :")
        with open("pass.txt","r") as f:
            data=f.readlines()
            for line in data :
                if line.startswith(app_name+":"):
                    print(f"your password for {app_name} is {line.split(':') [1]}")
                
    elif(task.lower()=="generate"):
        name=input("enter app name :")
        char="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
        password="".join(random.sample(char,l))
        with open("pass.txt","r") as f:
            data=f.read()
            if(name in data):
                print("password for this app already exists!!! Please view it")
            else:
                with open("pass.txt","a") as f:
                    print(f"your password for {name} is {password} ")
                    f.write(f"{name}: {password}\n")
    else:
        print("invalid choice!!!!!Please choose either generate or view ")
generate_pass()

        