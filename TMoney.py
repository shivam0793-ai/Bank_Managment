import json,sys,time
def Transfer_money():
    while(True):
      
     s_id=input("Enter Sender ID:")
     s_idPass=input("Enter password:")
     r_id=input("Enter Recever ID:")
     ammount=int(input("Enter ammout:"))
    
     with open("Data.json","r") as fp:
      data=json.load(fp)
    
    #Check Recever exit
     recevier=False
     for i in data:
        if i['id']==r_id:
            rr_id=i['id']
            recevier=True
            break
     else:
        print("Recever does not exit's")
        print("-"*76)
        time.sleep(5.1)
        continue
        
     id=False
     if (recevier):
      for i in data:
       if i['id']==s_id and i['Password']==s_idPass:
         id=True
         if int(i['Balance'])>=ammount:                    
            i['Balance']=int(i['Balance'])-ammount
         else:
            print("Ammount not match plese check Sender account balance")
     if(not id):
        print("Check Sender Id and password!")
     else:
        with open("Data.json",'w') as rp:
            json.dump(data,rp,indent=4)
        id=False
        for i in data:
            if i['id']==r_id:
                i['Balance']=int(i['Balance'])+ammount
                with open("Data.json","w") as rp:
                   json.dump(data,rp,indent=4)
     print("Trasfer again (y/n)")
     n=input().lower()
     if n=='n':
      break

    

