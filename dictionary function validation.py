def validate_name(name):
    if len(name) >= 3:
        if name[0].isupper():
            if " " not in name:
                if name.isalpha():
                    return True
                else:
                    print("Letters only")
                    return False
            else:
                print("letters only")
                return False
        else:
            print("upper case first letter")
            return False
    else:
        print("minimum 3 characters")
        return False

students={}

name=input("Enter Student Name: ")

while name.lower() !="stop":
    if validate_name(name):
        grade=input("Enter student Grade: ")
        while not grade.isdigit() or int(grade) > 100: 
            print("Grade must be a whole number between 0-100")
            grade=input("Enter student Grade: ")
        students[name]= int(grade)
    name= input("Enter Student Name: ")



for item in students:
    print(item, students[item])
    print("This is proof i've edited this")


