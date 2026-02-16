
import os
import json

# File to store tasks
DATA_FILE = "tasks.json"

# ANSI color codes for styling
class Colors:
    HEADER = '\033[95m'      # Magenta
    BLUE = '\033[94m'        # Blue
    CYAN = '\033[96m'        # Cyan
    GREEN = '\033[92m'       # Green
    YELLOW = '\033[93m'      # Yellow
    RED = '\033[91m'         # Red
    ENDC = '\033[0m'         # Reset
    BOLD = '\033[1m'         # Bold
    UNDERLINE = '\033[4m'    # Underline

# Global list to store tasks
tasks = []
next_id = 1

def load_tasks():
    """Loads tasks from the JSON file."""
    global tasks, next_id
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                tasks = json.load(file)
                if tasks:
                    next_id = max(task['id'] for task in tasks) + 1
                else:
                    next_id = 1
        except (json.JSONDecodeError, ValueError):
            tasks = []
            next_id = 1

def save_tasks():
    """Saves the current list of tasks to the JSON file."""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)
    except IOError as e:
        print(f"{Colors.RED}Error saving tasks: {e}{Colors.ENDC}")

def clear_screen():
    """Clears the console screen for better readability."""
    os.system('cls' if os.name == 'nt' else 'clear')

def add_task(description):
    """
    Adds a new task to the list.
    Args:
        description (str): The description of the task.
    """
    global next_id
    task = {
        'id': next_id,
        'description': description,
        'completed': False
    }
    tasks.append(task)
    next_id += 1
    save_tasks()  # Save changes
    print(f"{Colors.GREEN}✔ Task '{description}' added successfully!{Colors.ENDC}")

def view_tasks():
    """
    Displays all tasks in a formatted list.
    """
    if not tasks:
        print(f"\n{Colors.YELLOW}Your to-do list is empty.{Colors.ENDC}")
    else:
        # Header in Magenta
        print(f"\n{Colors.HEADER}{Colors.BOLD}--- Your To-Do List ---{Colors.ENDC}")
        
        # Column headers in Yellow
        header = f"{'ID':<5} {'Task':<30} {'Status':<10}"
        print(f"{Colors.YELLOW}{Colors.UNDERLINE}{header}{Colors.ENDC}")
        
        for task in tasks:
            if task['completed']:
                status = f"{Colors.GREEN}[x] Done{Colors.ENDC}"
                # Completed task description in Green
                desc = f"{Colors.GREEN}{task['description']}{Colors.ENDC}"
            else:
                status = f"{Colors.RED}[ ] Pending{Colors.ENDC}"
                # Pending task description in Cyan
                desc = f"{Colors.CYAN}{task['description']}{Colors.ENDC}"
            
            # ID in Blue
            print(f"{Colors.BLUE}{task['id']:<5}{Colors.ENDC} {desc:<40} {status:<10}")
        print(f"{Colors.YELLOW}{'-' * 50}{Colors.ENDC}")

def remove_task(task_id):
    """
    Removes a task by its ID.
    Args:
        task_id (int): The ID of the task to remove.
    """
    global tasks
    initial_count = len(tasks)
    tasks = [t for t in tasks if t['id'] != task_id]
    
    if len(tasks) < initial_count:
        save_tasks()  # Save changes
        print(f"{Colors.GREEN}✔ Task with ID {task_id} removed successfully.{Colors.ENDC}")
    else:
        print(f"{Colors.RED}✘ Task with ID {task_id} not found.{Colors.ENDC}")

def complete_task(task_id):
    """
    Marks a task as completed by its ID.
    Args:
        task_id (int): The ID of the task to complete.
    """
    found = False
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            found = True
            save_tasks()  # Save changes
            break
    
    if found:
        print(f"{Colors.GREEN}✔ Task with ID {task_id} marked as completed.{Colors.ENDC}")
    else:
        print(f"{Colors.RED}✘ Task with ID {task_id} not found.{Colors.ENDC}")

def main():
    """
    Main function to run the CLI application.
    """
    # Enable ANSI escape sequences on Windows 10+
    os.system('') 
    
    # Load tasks from file at startup
    load_tasks()
    
    while True:
        # Main Menu Header in Magenta
        print(f"\n{Colors.HEADER}{Colors.BOLD}=== To-Do List Menu ==={Colors.ENDC}")
        
        # Menu Options in Blue (Numbers in Yellow)
        print(f"{Colors.YELLOW}1.{Colors.ENDC} {Colors.BLUE}Add Task{Colors.ENDC}")
        print(f"{Colors.YELLOW}2.{Colors.ENDC} {Colors.BLUE}View Tasks{Colors.ENDC}")
        print(f"{Colors.YELLOW}3.{Colors.ENDC} {Colors.BLUE}Remove Task{Colors.ENDC}")
        print(f"{Colors.YELLOW}4.{Colors.ENDC} {Colors.BLUE}Mark Task as Completed{Colors.ENDC}")
        print(f"{Colors.YELLOW}5.{Colors.ENDC} {Colors.BLUE}Exit{Colors.ENDC}")
        
        # Input prompt in Yellow
        choice = input(f"\n{Colors.YELLOW}{Colors.BOLD}Enter your choice (1-5): {Colors.ENDC}")

        if choice == '1':
            description = input(f"{Colors.CYAN}Enter task description: {Colors.ENDC}")
            if description.strip():
                add_task(description)
            else:
                print(f"{Colors.RED}Task description cannot be empty.{Colors.ENDC}")
        
        elif choice == '2':
            view_tasks()
        
        elif choice == '3':
            view_tasks()
            try:
                task_id_input = input(f"{Colors.CYAN}Enter the ID of the task to remove: {Colors.ENDC}")
                if task_id_input.isdigit():
                    remove_task(int(task_id_input))
                else:
                    print(f"{Colors.RED}Please enter a valid numeric ID.{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.RED}Invalid input.{Colors.ENDC}")
        
        elif choice == '4':
            view_tasks()
            try:
                task_id_input = input(f"{Colors.CYAN}Enter the ID of the task to mark as completed: {Colors.ENDC}")
                if task_id_input.isdigit():
                    complete_task(int(task_id_input))
                else:
                    print(f"{Colors.RED}Please enter a valid numeric ID.{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.RED}Invalid input.{Colors.ENDC}")

        elif choice == '5':
            print(f"{Colors.CYAN}Exiting application. Goodbye!{Colors.ENDC}")
            break
        
        else:
            print(f"{Colors.RED}Invalid choice. Please select a valid option.{Colors.ENDC}")

if __name__ == "__main__":
    main()
