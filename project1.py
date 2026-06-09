tasks=[]
while True:
    print("1.Add Task")
    print("2.View Tasks")
    print("3.Exit")
    choice=input("Enter your choice:")
    if choice=="1":
        task=input("Enter your task:")
        tasks.append(task)
        print("Tak added successfully")
    elif choice =="2":
        for i in tasks:
            print("-",i)
    elif choice =="3":
        print("program closed")
        break
    else:
        print("invalid choice")