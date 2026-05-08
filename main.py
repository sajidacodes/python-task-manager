import json

def create_new_file():
  try:
    with open("tasks.json", "x") as f:
      json.dump([], f, indent= 4)
    print("\n     A new task file has been created 📂")
  except FileExistsError:
    print("\n     The file already exists; it cannot be created again.⚠️")

def add_task():
  task = input("\nEnter a new task:")

  with open("tasks.json", "r") as f:
    tasks = json.load(f)

    tasks.append({"task": task})

    with open("tasks.json", "w") as f:
      json.dump(tasks, f, indent=4)
    print("\n     The task was successfully added ✅")

def show_tasks():
  try:
    with open("tasks.json", "r") as f:
      tasks = json.load(f)
    print("\n   Task list 📖:")
    print()
    for i, task in enumerate(tasks, start=1):
      print(f"{i}. {task['task']}")
  except FileNotFoundError:
    print("\n     There is no task file yet; create one first.⚠️")
  
def main():
  while True:
    print("\n1. Create a new file")
    print("2. Add a task")
    print("3. View tasks")
    print("4. Exit")

    choice = input("\nChoose an option:")

    if choice == "1":
      create_new_file()
    elif choice == "2":
      add_task()
    elif choice == "3":
      show_tasks()
    elif choice == "4":
      print("Good bye 👋☺️")
      break
    else:
      print("\n     Incorrect choice, please try again.")

if __name__ == "__main__":
  main()

  
