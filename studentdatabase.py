students = []
user=0
while user != 4 :
    print("This is student database")
    print("1.Add student")
    print("2.Remove student")
    print("3.Search student")
    print("4.View student")
    print("5.Exit")
    
    user = int(input("Enter ur choice"))
    if user == 1:
        print("U can add the student which u want to be added in ur database ")
        name= input("Add the students name-")
        rollno=input("Add the students rollno-")
        marks= input("Add the students total marks-")
        student = {
            "name"   :  name ,
            "rollno" : rollno ,
            "marks"  : marks 
        }
        students.append(student)

    elif user == 2 :
        print("If u want to remve any students from the database u can do it here")
        remove = int(input("Enter students gr no to be removed- "))
        students.pop(remove-1)
        print("Your updated student list is-")
        for i in students:
            print("Name:", i["name"])
            print("Roll:", i["rollno"])
            print("Marks:", i["marks"])

    elif user == 3 :
        print("Here u can search a studewnt from our database")
        na = input(" Students name for whom u are searching-" )
        for i in students:
            if na == i["name"] :
                print("Student found")
                print("Name:", i["name"])
                print("Roll:", i["rollno"])
                print("Marks:", i["marks"])
            else:
                print("Student not there")
    elif user == 4:
        print("Here u can view ur students info ")
        for i in students:
            print("Name:", i["name"])
            print("Roll:", i["rollno"])
            print("Marks:", i["marks"])
    elif user == 5 :
        print("U are exiting the student list")
    else :
        print("Invalid input")