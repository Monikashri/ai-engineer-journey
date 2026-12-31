import json

FILE = "tasks.json"

def load_tasks():
    try:
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []                      # first run: no file yet

def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)

def add_task(tasks, title):
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": new_id, "title": title, "done": False})
    save_tasks(tasks)

def list_tasks(tasks):
    if not tasks:
        print("No tasks yet")
    for t in tasks:
        mark = "x" if t["done"] else " "
        print(f'[{mark}] {t["id"]}. {t["title"]}')

def complete_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            return
    print("Task not found")
def delete_task(tasks, task_id):
    print("task id...",tasks)
    for t in tasks:
            if t["id"] == task_id:
                 tasks.pop(task_id)
                 save_tasks(tasks)
                 return
    # print("Task not found")
    
def main():
    tasks = load_tasks()
    while True:
        choice = input("\n1) Add  2) List  3) Complete  4) delete 5) Quit: ").strip()
        if choice == "1":
            title = input("Task: ").strip()
            if title:
                add_task(tasks, title)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            try:
                complete_task(tasks, int(input("Task id: ")))
            except ValueError:
                print("Enter a number")
        elif choice == "4":
            try:
                delete_task(tasks, int(input("Task id: ")))
            except ValueError:
                print("Enter a number") 
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()