
def main():
    print("========================")
    print("       TASKTRACK")
    print("========================")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        print("Your tasks will appear here.")

    elif choice == "2":
        task = input("Enter your task: ")
        print(f"Task added: {task}")

    elif choice == "3":
        print("Goodbye!")

    else:
        print("Invalid option!")


if __name__ == "__main__":
    main()
