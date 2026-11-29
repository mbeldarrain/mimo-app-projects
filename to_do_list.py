todo_list = []
while True:
  print("Options: ")
  print("1) Add Task")
  print("2) Remove Task")
  print("3) Quit")
  choice = input()
  if choice == "1":
    print("Adding task")
    new_task = input()
    todo_list.append(new_task)
    print(f"{new_task} added")
  elif choice == "2":
    if not todo_list:
      print("Empty list")
    else:
      todo_list.pop()
 
  elif choice == "3":
    print("Quitting")
    break
  if not todo_list:
   print("Yout ToDo list is empty")
  else:
   index = 1
   for task in todo_list:
    print(f"{index}. {task}")
    index +=1
