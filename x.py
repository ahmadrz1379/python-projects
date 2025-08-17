import datetime

# لیست رکوردها
records = []

# افزودن رکورد
def add_record(service, username, password):
    data = {
        "id": len(records) + 1,
        "service": service,
        "username": username,
        "password": password,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "updated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    records.append(data)
    print(f"Record added for {service} - {username}")

# نمایش رکوردها
def list_records():
    if not records:
        print('No record found.')
    else:
        for item in records:
            display_record = {k: v for k, v in item.items() if k != "password"}
            print(display_record)

# جستجوی رکورد
def find_record(service=None, username=None):
    found = False
    for item in records:
        if service and username:
            condition = (item['service'] == service and item['username'] == username)
        elif service:
            condition = (item['service'] == service)
        elif username:
            condition = (item['username'] == username)
        else:
            condition = False
        
        if condition:
            display_item = {k: v for k, v in item.items() if k != "password"}
            print(display_item)
            found = True

    if not found:
        print('Record not found.')

# برنامه اصلی
def main():
    while True:
        print("\n1. Add record")
        print("2. List records")
        print("3. Find record")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            service = input("Service: ")
            username = input("Username: ")
            password = input("Password: ")
            add_record(service, username, password)
        elif choice == "2":
            list_records()
        elif choice == "3":
            service = input("Service (leave blank if not needed): ")
            username = input("Username (leave blank if not needed): ")
            service = service if service else None
            username = username if username else None
            find_record(service, username)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
