class ToDoList:
    def __init__(self):
        self.tasks = []
    def view_tasks(self):
        if not self.tasks:
            print("No tasks added yet.")
        else:
            print("Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")
    def add_task(self):
        task = input("Add a task: ")
        self.tasks.append(task)
        print(f"Task '{task}' added.")
    def remove_task(self):
        self.view_tasks()
        try:
            task_num = int(input("Enter task number to remove: "))
            if 1 <= task_num <= len(self.tasks):
                removed_task = self.tasks.pop(task_num - 1)
                print(f"Task '{removed_task}' removed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input.")
    def run(self):
        
        while True:
            print("\n1. View tasks")
            print("2. Add task")
            print("3. Remove task")
            print("4. Exit")
            option = input("Choose an option: ")
            if option == "1":
                todo.view_tasks()
            elif option == "2":
                todo.add_task()
            elif option == "3":
                todo.remove_task()
            elif option == "4":
                print("Now closing the ToDoList. have a wonderful day, Bye!!!")
                break
            else:
                print("Invalid option.")
if __name__ == "__main__":
    todo = ToDoList()
    todo.run()