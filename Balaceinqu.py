import json,datetime,time
def CheckBal(id):
    with open("Data.json",'r') as fp:
        data=json.load(fp)
        for i in data:
           if i['id']==id:            
            print(f"Dear Customer, your account ending {id[-4:]} has a balance of ₹{i['Balance']} as of {datetime.datetime.now().strftime("%d-%b-%Y, %I:%M %p")}.Thank you for banking with us.")
            time.sleep(10.10)            
            break
           

