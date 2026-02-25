try: # this the try block for reading the tasks from the file.. if the file is not found then it will raise a FileNotFoundError and we will handle it in the except block..
    with open("tasks.txt", "r") as file:
        tasks = file.read().splitlines()
except FileNotFoundError:
    tasks = []

def save_tasks(): # this is the function for saving the tasks to the file.. it will write the tasks to the file and each task will be written in a new line..
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n") 

while True:

    print("1. Add task")
    print("2. View all task")
    print("3. delete task")
    print("4. Exit")

    try:
        choose = int(input("Enter your choice:  "))
    except ValueError:
        print("invalid input.. please enter a valid choice..")
        continue

    if choose == 1:
        new_task = input("Enter the new task..  ")
        if new_task.strip() == "":
            print("task cannot be empty .. please enter a valid task..")
            continue
        tasks.append(new_task)
        save_tasks() 
        print("task added successfully..  ", tasks)

    elif choose == 2:
        print("-" *20)
        for i, task in enumerate(tasks): #enumerate() function is used to get the index and value of the task in the list.
            print(f"{i+1}. {task}")  #i+1 is used to display the task number starting from 1 instead of 0.
        print("-" *20)
    
    elif choose == 3:
        try:
          delete_task = int(input("enter the task number to delete the task..."))
        except ValueError:
            print("invalid input.. please enter a valid task number.. ")
            continue
        if 1 <= delete_task <= len(tasks): #check if the task number is valid or not.. if it is valid then delete the task from the list.
            tasks.pop(delete_task-1)                       #pop() function is used to remove the task from the list.. 
                                                                 #delete_task-1 is used to get the index of the task in the list.. 
                                                                 # because the task number starts from 1 and the index starts from 0.
            print("task deleted successfully..  ", tasks)
        else:
            print("invalid task number.. ")

    elif choose == 4:
        print("this is end of the program..  ")
        break
    else:
        print("invalid choice.." \
        "please try again..")