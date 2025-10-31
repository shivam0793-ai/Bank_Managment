import json
def deposit(id):
    money = input("How much you want to deposit: ")

    if money.isdigit():
        money = int(money) 
        updated = False

        with open("Data.json", 'r') as fp:
            data = json.load(fp)

        for i in data:
            if i['id'] == id:  
                i['Balance'] = int(i['Balance']) + money
                updated = True
                print(f"✅ ₹{money} deposited successfully!")
                print(f"💰 New Balance: {i['Balance']}")
                break

        # write updated file
        if updated:
            with open("Data.json", 'w') as fp:
                json.dump(data, fp, indent=4)
        else:
            print("❌ Account ID not found.")

    else:
        print("❌ Enter valid amount!")
