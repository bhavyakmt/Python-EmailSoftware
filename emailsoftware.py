import json

def load_data():
    with open("C:\\Users\\Bhavy\\OneDrive\\Desktop\\Coding\\python VSC\\.vscode\\projects\\EmailSoftware\\data.json", "r") as file:
        return json.load(file)


def save_data(data):
    with open("C:\\Users\\Bhavy\\OneDrive\\Desktop\\Coding\\python VSC\\.vscode\\projects\\EmailSoftware\\data.json", "w") as file:
        json.dump(data, file, indent=4)

while True:
    print("-"*100)
    introduction=input("type\n*reg* for registration,\n*login* to log into your existing account\n*Clear* to clear the data file\nType : ").lower()

    #registration
    if introduction=="reg":
        
        data={} 
        data = load_data()  

        us=input("Create your username : ")

        if us in data:
            print("This username already exists!")
            break
                    
        data[us]={
            "pass":"",
            "phno":"",
            "note":"",
            "inbox":[],
            "sent":[]
        }

        

        data[us]["pass"]=input("Create your password : ")
        data[us]["phno"]=int(input("Enter your Phone Number : "))


        save_data(data)

        print("-"*80)
        print("Account Created Successfully")
        print("-"*80)
        


    #Login
    elif introduction=="login":
        data = load_data()

        askusername=input("Enter username : ")

        #Whether username is already in data, if yes, move on to ask Password
        if askusername in data:
            askpass=input("Enter password : ")

            if askpass==data[askusername]["pass"]:
                print("-"*70)
                print("Logged in successfuly")
                print("-"*70)
                print(" 1. Add Note (*addnote*)\n"
                      ,"2. View Note (*viewnote*)\n"
                      ,"3. Delete Note (*delnote*)\n"
                      ,"4. Compose Email (*compose*)\n"
                      ,"5. Inbox (*inbox*)\n"
                      ,"6. Sent Emails (*sent*)\n"
                      ,"7. Change Password (*changepass*)\n"
                      ,"8. Logout (*logout*)")
                print("-"*60)
                choice=input("enter : ")
                

                #ADD Note
                if choice=="addnote":                
                    data[askusername]["note"]=input("Enter your Note : ")
                    save_data(data)

                    print("added your note successfully")

                #View Note
                elif choice=="viewnote":
                    if data[askusername]["note"] != "":
                        print(data[askusername]["note"])
                    else:
                        print("no notes to view")

                #Delete Note
                elif choice=="delnote":
                    data[askusername]["note"]=""
                    save_data(data)
                    print("note deleted successfully")

                #Compose & Sent
                elif choice=="compose":

                    data = load_data()

                    print("-"*70)

                    print("Sender's Username : ",askusername) 
                    print("-"*70)                              
                    receiver=input("Enter Reciever's Username : ")
                    print("-"*70)
                    subject=input("Enter Subject : ")                    
                    body=input("Message : ")

                    mail={
                        "Sender":askusername,
                        "Receiver":receiver,
                        "Subject":subject,
                        "Message":body
                    }

                    data[askusername]["sent"].append(mail)
                    data[receiver]["inbox"].append(mail)
                    
                    save_data(data)
                    
                    print("-"*70,"\nSent Successfully")
                    print("-"*70)

                elif choice=="sent":
                    if data[askusername]["sent"]==[]:
                        print("You dont have any sent messages.")
                    else:
                        for mail in data[askusername]["sent"]:
                            print("Reciever : ",mail["Receiver"])
                            print("-"*70)
                            print("Subject : ",mail["Subject"])
                            print("Message : ",mail["Message"])
                            print("-"*70)
                        

                #Inbox
                elif choice=="inbox":
                    if data[askusername]["inbox"]==[]:
                        print("Your inbox is empty!")
                    else:
                        for mail in data[askusername]["inbox"]:
                            print("-"*70)
                            print("\n")
                            print("-"*70)
                            print("Sender : ",mail["Sender"])
                            print("-"*70)
                            print("Subject : ",mail["Subject"])
                            print("Message : ",mail["Message"])
                            print("-"*70)


                #Change Password
                elif choice=="changepass":
                    askphno=int(input("Enter your phone number : "))
                    
                    #Confirming Phone Number
                    if askphno==data[askusername]["phno"]:
                        data[askusername]["pass"]=input("Create new password : ")
                        save_data(data)
                    else:
                        print("phone number did not match. Logged out for security reasons!")
                        exit()        

                #Logout
                elif choice=="logout":
                    print("-"*80)
                    print("Logged out successfuly")
                    print("-"*80)
                    break
                    exit()            

            else:
                print("Wrong Password")
                break
        
        else:
            print("no such username was found")
            break
    elif introduction == "clear":
        confirm = input("This will delete all accounts and emails. continue ? (y/n): ").lower()

        if confirm == "y":
            save_data({})
            print("Data file cleared!")
        else:
            print("Clear cancelled.")