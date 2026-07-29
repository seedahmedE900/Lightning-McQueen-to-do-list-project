tasks = []
status = []
print("Welcome again, hope you're going to achaive more goals today!")
while True:
    print(" 1- Add a Task\n","2- View my to-do list\n","3- Mark a task as Done\n","4- Remove a Task\n","5- Quit\n")
    choice = input("what's in your mind?\n")
    if choice == "1" or choice == "Add a Task":
        while True:
            task = input("Add your new tasks:\n")
            if task == "back":
                break
            tasks.append(task)
            status.append("Pending")
            print("Task added!")
    elif choice == "2" or choice == "View my To-Do list":
        if len(tasks) == 0:
            print("your list is empty!\n")
        else:
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]} - {status[i]}\n")
    elif choice == "3" or choice == "Mark a task as Done":
        while True:
            n = input("select the task's number!:\n")
            if n == "back":
                break
            task_number = int(n)
            i = task_number - 1
            if i >= 0 and i <= len(tasks):
                status[i] = "Done"
                print("Task marked as done!")
            else:
                print("Not valid, try again!\n")
    
    elif choice == "4" or choice == "Remove a Task":
        n = input("select the task's number!:\n")
        if n == "back":
            break
        task_number = int(n)
        i = task_number - 1
        if i >= 0 and i <= len(tasks):
                tasks.pop(i)
                status.pop(i)
                print("Task removed!\n")
        else:
            print("Not valid, try again!\n")
    elif choice == "5" or choice == "Quit":
        print("see you next time with more done achievements!")
        break
