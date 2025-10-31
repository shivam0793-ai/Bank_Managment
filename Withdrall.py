import json
def withmoney(id):
    money = input("How much you want to withdraw: ")
    if money.isdigit():
        money = float(money) 
        updated = False

        with open("Data.json", 'r') as fp:
            data = json.load(fp)

        for i in data:
            d=False
            if i['id'] == id:
                d=True
                if float(i['Balance'])>=float(money):
                    i['Balance']=float(i['Balance'])-float(money)                               
                    updated = True
                    print(f"✅ ₹{money} Withdraw successfully!")
                    print(f"💰 New Balance: {i['Balance']}")
                else:
                    for i in data:
                       if i['id']==id:
                           print(f"Balance is low ,Your current balace is {i['Balance']}")
                           break
        if(not d):
                print("Id not match")
            
        if updated:
            with open("Data.json", 'w') as fp:
                json.dump(data, fp, indent=4)

    else:
        print("Enter valid amount!")
