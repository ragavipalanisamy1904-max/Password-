from cryptography.fernet import Fernet

print("1. Generate Key")
print("2. Protect File")
print("3. Restore File")

choice = input("Enter your choice: ")

if choice == "1":
    key = Fernet.generate_key()
    with open("secret.key", "wb") as f:
        f.write(key)
    print("Key generated and saved!")

elif choice == "2":
    with open("secret.key", "rb") as f:
        key = f.read()

    fernet = Fernet(key)

    filename = input("Enter file name: ")

    with open(filename, "rb") as f:
        data = f.read()

    protected = fernet.encrypt(data)

    with open(filename + ".protected", "wb") as f:
        f.write(protected)

    print("File protected successfully!")

elif choice == "3":
    with open("secret.key", "rb") as f:
        key = f.read()

    fernet = Fernet(key)

    filename = input("Enter protected file name: ")

    with open(filename, "rb") as f:
        data = f.read()

    restored = fernet.decrypt(data)

    output_name = input("Enter restored file name: ")

    with open(output_name, "wb") as f:
        f.write(restored)

    print("File restored successfully!")

else:
    print("Invalid choice!")
