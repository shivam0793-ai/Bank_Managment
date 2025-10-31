import os,json,random,time
def create_account():
    print("---- Create New Bank Account ----")
    st={}
    while True:
        name = input("Enter Full Name: ").strip()
        if name.replace(" ", "").isalpha():
            uid=""
            for i in range(5):
                uid+=str(random.choice(range(1,1000)))
            st['id']=uid
            st["Name"]=name
            break
        print("Enter a valid name (letters only)")

    while True:
        age = input("Enter Age: ").strip()
        if age.isdigit() and int(age) >= 18:
            st["Age"]=age
            break
        print(" Age must be a number and >= 18")

    while True:
        number = input("Enter Mobile Number: ").strip()
        if number.isdigit() and len(number) == 10:
            st["Number"]=number
            break
        print(" Mobile must be 10 digits! Try again...")

    while True:
        email = input("Enter Email: ").strip()
        if email[0:2].isalpha() and "@" in email and email.endswith("@gmail.com"):
            st["Email"]=email
            break
        print("Enter valid Gmail ID")

    
    address = input("Enter Address: ").strip()
    st["Address"]=address

  
    while True:
        password =input("Enter Password (min 4 chars): ").strip()
        if len(password) >= 4:
            st["Password"]=password
            break
        print("Password must be at least 4 characters")

   
    while True:
        deposit = input("Enter Initial Deposit: ").strip()
        if deposit.isdigit() and int(deposit) >= 500:
            st["Balance"]=deposit
            st['th']=time.time()+":Depost:"+deposit
            break
        print("Minimum deposit is ₹500")

    
    while True:
        nominee = input("Enter Nominee Name: ").strip()
        if nominee.replace(" ", "").isalpha():
            st['Nominee']=nominee
            break
        print("Enter valid nominee name")

    print("✅ Account Created Successfully!")
    print(f"Welcome {name}! Your starting balance is ₹{deposit}")


    if os.path.exists('Data.json'):
      with open("Data.json",'r') as fp:
       data=json.load(fp) 
    else:
     data=[]
    with open('Data.json','w') as fp:
        data.append(st)
        json.dump(data,fp,indent=4)
        print("Data Added Successfully")