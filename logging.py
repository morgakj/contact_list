
confirm_pin =int(input("enter your pin to logging:"))
confirm_level = int(input("enter your level to confirmed:"))

bio_data ={
    "name":"Yusuf justice",
    "pin":2023,
    "level":10,
    "salary":400000,
    "D.O.B":1999,
    "highest_qualification":"Bsc.ED",
    "username":"morgakj",
    "marital_status":"single",
    "year_of_retiremment":2050
    


}
if bio_data["pin"]==confirm_pin:
    if bio_data["level"]==confirm_level:
        if bio_data["level"] >=10:
            for key,value in bio_data.items():
                print(key, value)
        
            
    else:
        print("you are not qualify to se you credentials")
        print("sorry you can not see your creds")
    print("logging successfully",bio_data["name"])
else:
    print("you log in with incorrect credentials")

