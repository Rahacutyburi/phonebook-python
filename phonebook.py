import sys
def initial_phonebook():
    rows,cols = int(input("Please enter initial number of contacts")), 5
    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d details in the following oder (ONLY):"% (i+1))
        print("......................................")
        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(str(input("Enter name*")))
                if temp[j] == " " or temp[j] == " ":
                    sys.exit(
                        "Name is a mandatory field. Process exiting due to blank field....")
                if j == 1:
                    temp.append(int(input("Enter number*:")))
                if j == 2:
                    temp.append(str(input("Enter e-mail address: ")))
                if temp[j] == " " or temp[j] == " ":
                    temp[j] = None
                if j == 3:
                    temp.append(str(input("Enter date of birth(dd/mm/yy):")))
                if temp[j] == " " or temp[j] == " ":
                    temp[j] = None
                if j == 4
                temp.append(str(input("Enter category(Family/Friends/Work/Others):")))
                if temp[j] == " " or temp[j] == " ":
                    temp[j] = None

                    
def remove_existing(pb):
    query = str(input("Please enter the name of the contact you wish to remove"))
    temp = 0
    for i in range(len(pb)):
        if query == pb[i][0]:
            temp +=1
            print(pb.pop(i))
            print("this querty has now been removed")
            return pb
    if temp == 0:
        print("Sorry, you have entered an invalid query./nPlease recheck and try agan later.")
        return pb
    def delete_all(pb):
        return pb.clear()
    def search_existing(pb):
        choice = int(input("Enter search criteria\n\n\n 1. Name\n2. Number\n3. Email-id\n4. DOB\n5. Category(Family/Freiends/Works\ others\) /nPlease Enter " ))
        temp = []
        check = -1
        if choice == 1:
            query =str(input("Please enter the name of the contact:"))
            for i in range(len(pb)):
                if query ==pb[i][0]:
                    check = i
                    temp.append(pb[i])
                elif choice ==2: