import json,os
def login():
    a=0
    while(a<3):
        M="\033[35m";BM="\033[95m";B="\033[1;35m";U="\033[4;35m";BG="\033[45m";R="\033[0m"
        name=input(f"{B}Name:{R}")
        password=input(f"{B}Password:{R}")
        with open("Data.json",'r') as fp:
         data=json.load(fp)
         ad=False
         for i in data:
            if i['Name']==name and i['Password']==password:
                return True,i['id']
                break     
         if(not ad):
           a+=1
           if a!=3:
              print("\033[31m❌ Incorrect password! Please try again.\033[0m")
           else:
              print("\033[33m⚠️ Too many failed attempts! Account temporarily locked.\033[0m")


                
