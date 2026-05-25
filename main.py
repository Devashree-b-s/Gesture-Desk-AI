from clap_open import run_clap_open
from face_mesh import run_face_mesh
from virtual_mouse import run_virtual_mouse


def main():
    while True:
        print("\n===== GestureDesk AI =====")
        print("1. Clap to Open")
        print("2. Face Mesh")
        print("3. Virtual Mouse & Keyboard")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_clap_open()
        elif choice == "2":
            run_face_mesh()
        elif choice == "3":
            run_virtual_mouse()
        elif choice == "4":
            print("Exiting GestureDesk AI...")
            break
        else:
            print("Invalid choice. Try again.")


main()