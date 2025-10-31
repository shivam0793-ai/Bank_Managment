from newaccount import create_account 
from Login import login
from Deposit import deposit
from Withdrall import withmoney
from Balaceinqu import CheckBal
from TMoney import Transfer_money
print("\033[1;36m" + "="*50)
print("        🏦 WELCOME TO PYTHON BANK SYSTEM 🏦")
print("="*50 + "\033[0m")
while(True):
 print("""
 \033[1;32m1.\033[0m ✅ Create a new bank account
 \033[1;32m2.\033[0m 🔐 Login / verify account
 \033[1;32m3.\033[0m ✅ Exit""")

 choice = input("\033[1;33mEnter your choice (1-8): \033[0m")
 print("\033[1;34mYou selected option ->", choice, "\033[0m")
 match choice:
    case '1':
        create_account()
    case '2':
        res,id=login()
        if (res):
            print(f"\033[35m✅ Login successful! Welcome to your account.\033[0m")
            while(True):
                 print("""\033[1;32m3.\033[0m 💰 Check balance
          \033[1;32m4.\033[0m ➕ Deposit money
          \033[1;32m5.\033[0m ➖ Withdraw money
          \033[1;32m6.\033[0m 🔁 Transfer money
          \033[1;32m7.\033[0m 📜 View transaction history
          \033[1;32m8.\033[0m 🚪 Exit""")    
                 choice = input("\033[1;33mEnter your choice (3-8): \033[0m")
                 match(choice):
                  case '3':
                    CheckBal(id)
                  case '4':
                    deposit(id)
                  case '5':
                    withmoney()
                  case '6':
                       Transfer_money()                       
                  case '7':pass
                  case '8':
                   print("\033[36m👋 You have successfully logged out. See you again!\033[0m")
                   break
                  case _:
                    print("Invalid Choice! Try again.")
    case '3':
         print("\033[92m✅ You have safely logged out. Thank you for banking with us. Visit again.\033[0m")
         break
    case _:
       print("Invalid")