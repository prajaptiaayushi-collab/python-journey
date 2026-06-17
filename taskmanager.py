
task = []
user=0
while user != 4 :
    print("This is ur to do list")
    print("1.Add Task")
    print("2.Remove task")
    print("3.View task")
    print("4.Exit")
    
    user = int(input("Enter ur choice"))
    if user == 1:
        print("U can add the task which u want to be added in ur list ")
        add = input("Add the task-")
        task.append(add)
    elif user == 2 :
        print("U can remove the done tasks")
        remove = int(input("Enter task no to be removed- "))
        task.pop(remove-1)
        print("Your new list is-")
        for i in task:
            print(i)
    elif user == 3:
        print("Here u can view ur to do list")
        for i in task:
            print(i)
    elif user == 4 :
        print("U are exiting the to do list")
    else :
        print("Invalid input")