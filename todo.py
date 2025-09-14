# Data Store
options_dict = {
    "A": "Add a task",
    "V": "View tasks",
    "D": "Delete a Task",
    "Q": "Quit from the app"
}

def view_tasks(todo_list):
    if not todo_list:
        print("Your to-do list is empty.")
    else:
        for index, task in enumerate(todo_list):
            print(f"{index + 1}. {task}")

def read_file(file_name):
    try:
        with open(file_name, 'r') as todo_file:
            return [task.strip() for task in todo_file.readlines()]
    except FileNotFoundError:
        return []

def save_file(file_name, todo_list):
    with open(file_name, 'w') as save_file:
        for task in todo_list:
            save_file.write(task + '\n')

def show_options():
    print("\nOptions:")
    for key, value in options_dict.items():
        print(f"  {key} - {value}")

def main():
    file_name = "todo_list.txt"
    todo_list = read_file(file_name)
    print("Welcome to 'To-Do List' Application\n")

    running = True
    while running:
        show_options()
        choice = input("Choose any option\n> ").capitalize()
        valid_options = list(options_dict.keys())

        if choice in valid_options:
            print(f"Choosed Option: {options_dict[choice]}")
            if choice == "A":
                print("Adding a new task...")
                task_desc = input("Enter the task description...\n> ")
                todo_list.append(task_desc)
                save_file(file_name, todo_list)
                print("Task added successfully...")

            elif choice == "V":
                view_tasks(todo_list)

            elif choice == "D":
                view_tasks(todo_list)
                if not todo_list:
                    continue
                try:
                    task_num_str = input("Enter the task number to delete...\n> ")
                    task_num = int(task_num_str)
                    delete_task_index = task_num - 1

                    if 0 <= delete_task_index < len(todo_list):
                        del todo_list[delete_task_index]
                        save_file(file_name, todo_list)
                        print("Task deleted successfully.")
                    else:
                        print("Invalid Task number.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

            elif choice == "Q":
                save_file(file_name, todo_list)
                print("Exit...")
                running = False

        else:
            print("Please choose a valid option.")

if __name__ == "__main__":
    main()
