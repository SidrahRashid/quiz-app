# run.py
import os

def main():
    print("Choose mode:")
    print("1. Play with Pygame (desktop)")
    print("2. Play on Browser (Flask app)")
    choice = input("Enter 1 or 2: ")

    if choice == '1':
        os.system("python pygame_quiz.py")
    elif choice == '2':
        os.system("python app.py")
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
