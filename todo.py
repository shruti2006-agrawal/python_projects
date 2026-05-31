tasks = []

while True:
    print("\n1. Add Task")
    print("2. Check Task")
    print("3. Remove Task")
    print("4. Complete Task")
    print("5. Exit")
    
    choice = input("Enter Choice: ")
    
    if choice == "1":
        task = input("Enter Task: ")
        tasks.append({"task" : task, "done" : False})
        print("Task Added!")
        
    elif choice == "2":
        for i, task in enumerate(tasks, start = 1):
            print(i, task["task"])
            
            if task["done"]:
                print(i, task["task"], "[Done]")
        
    elif choice == "3":
         remove_task = int(input("Enter Task Number: "))
         removed = tasks.pop(remove_task - 1)
         print("Task", removed["task"],"is removed!")
         
    elif choice == "4":
        number = int(input("Enter Task Number:"))
        print(tasks[number - 1]["task"], "is done!")
    
    elif choice == "5":
          print("Goodbye!")
          break
          
    else:
        print("Invalid Choice!")