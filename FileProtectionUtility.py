# File Protection Utility
# This program protects file content by encoding it using Base64
# and restores the original content when required.

import base64
import os


def protect_file(input_file, protected_file):
    """
    Reads the input file, encodes its content into Base64,
    and saves it to the protected file.
    """
    try:
        with open(input_file, "rb") as file:
            data = file.read()

        # Encode data to Base64
        encoded_data = base64.b64encode(data)

        with open(protected_file, "wb") as file:
            file.write(encoded_data)

        print(f"File protected successfully!")
        print(f"Protected file saved as: {protected_file}")

    except FileNotFoundError:
        print("Error: Input file not found.")
    except Exception as e:
        print(f"Error: {e}")


def restore_file(protected_file, restored_file):
    """
    Reads the protected Base64 file, decodes it,
    and restores the original content.
    """
    try:
        with open(protected_file, "rb") as file:
            encoded_data = file.read()

        # Decode Base64 data
        decoded_data = base64.b64decode(encoded_data)

        with open(restored_file, "wb") as file:
            file.write(decoded_data)

        print("File restored successfully!")
        print(f"Restored file saved as: {restored_file}")

    except FileNotFoundError:
        print("Error: Protected file not found.")
    except Exception as e:
        print(f"Error: {e}")


def main():
    print("=== File Protection Utility ===")
    print("1. Protect a file")
    print("2. Restore a file")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        input_file = input("Enter the file name to protect: ")
        protected_file = input("Enter the protected file name: ")
        protect_file(input_file, protected_file)

    elif choice == "2":
        protected_file = input("Enter the protected file name: ")
        restored_file = input("Enter the restored file name: ")
        restore_file(protected_file, restored_file)

    else:
        print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()