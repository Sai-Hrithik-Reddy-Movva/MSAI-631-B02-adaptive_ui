import os
# main.py
PREFERENCE_FILE = 'user_preference.txt'

def get_user_theme():
    if os.path.exists(PREFERENCE_FILE):
        with open(PREFERENCE_FILE, 'r') as f:
            return f.read().strip()
    return 'light'
def save_user_theme(theme):
    with open(PREFERENCE_FILE, 'w') as f:
        f.write(theme)
    print(f"Theme saved: {theme}")
def show_ui(theme):
    print("---------------------------------------")
    if theme == 'dark':
        print("This is the Dark Mode UI.")
        print("The background is dark and text is light.")
    else:
        print("This is the Light Mode UI.")
        print("The background is light and text is dark.")
    print("---------------------------------------")
def main():
    current_theme = get_user_theme()
    print(f"Welcome back! Your last saved theme was '{current_theme}'.")
    show_ui(current_theme)
    print("\nDo you want to change the theme?")
    choice = input("Type 'dark' for Dark Mode or 'light' for Light Mode (or 'quit' to exit): ").lower()

    if choice in ['dark', 'light']:
        save_user_theme(choice)
        show_ui(choice)
    elif choice == 'quit':
        print("Goodbye!")
    else:
        print("Invalid choice. The theme remains unchanged.")

if __name__ == "__main__":
    main()
