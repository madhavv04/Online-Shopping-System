# from itertools import count
from config import cur
from config import con

class Register:
    
    def __init__(self):
        pass

    def create_user(self):
        
        Full_name = input("enter  full name : ")
        email = input("enter  email : ")
        password = input("enter  password : ")
        address = input("enter  address : ")
        role = input("enter  role : ")
        phone = input("enter  phone : ")
        
        query = "insert into user(Full_Name,email,password,phone,address,role) values (%s,%s,%s,%s,%s,%s)"
        
        # Data that must be input by the user
        data = (Full_name,email,password,phone,address,role)
        
        cur.execute(query,data)
        # Value will be stored permanently if commit is done otherwose it will store value temporary
        con.commit()

        # ---------------- SUCCESS MESSAGE ----------------

        if role == "admin":
            print("Admin Register Successfully✅")
        else :
            print("Customer Register Successfully✅")

# --------------- LOGIN ---------------

class Login:

    def __init__(self):
        pass

    def authentication(self):
    

        email =  input("Enter your email : ")
        password = input("Enter your password : ")

        query = "select * from user where email = %s and password = %s "

        # print(query)

        cur.execute(query,(email,password))

        credentials = cur.fetchone()
        print(credentials)

        if credentials == None :
            print("Email and Password does not matches")
            return None
        
        user_role = credentials[6]
        
        if user_role == 'admin': 
            print(f"{credentials[6]}! Login Succesfully ✅ ")
        
        elif user_role == 'customer':
            print(f"{credentials[6]} Login Succesfully ✅ ")
        
        else :
            print(f"Unknown user {credentials[6]}! ")

        return credentials


