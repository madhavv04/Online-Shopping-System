from auth import Login,Register
from admin_menu import Admin
from customer_menu import customer_menu  

class MainApp:
    
    def start(self):
        while True:
            print("-"*10)
            print("Main Menu : ")
            print("1. Login")
            print("2. Register")
            print("3. Exit")
            print("-"*10)

            choice = input("Choose an option (1/2/3): ").strip()

            if choice == '1':
                user = Login().authentication()
                
                if user:
                    role = user[6]
                    if role == "admin":
                        Admin().Admin_actions()
                    else:
                        customer_menu(user)  # function handles customer session

            elif choice == '2':
                Register().create_user()

            elif choice == '3':
                print("Exiting the program...")
                break

            else:
                print("Invalid Choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    app = MainApp()
    app.start()
    
