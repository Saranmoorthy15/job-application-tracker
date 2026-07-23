print("=" * 50)
print("         JOB APPLICATION TRACKER")
print("=" * 50)

applications = []


def add_application():
    print("\n--- Add Job Application ---")

    company = input("Enter Company Name: ")
    role = input("Enter Job Role: ")
    location = input("Enter Location: ")
    date = input("Enter Date Applied (DD-MM-YYYY): ")
    status = input("Enter Status (Applied/Interview/Rejected/Selected): ")

    job = {
        "Company": company,
        "Role": role,
        "Location": location,
        "Date": date,
        "Status": status
    }

    applications.append(job)

    print("\nJob Application Added Successfully!\n")


def view_applications():
    print("\n--- Job Applications ---")

    if len(applications) == 0:
        print("No applications found.\n")
        return

    count = 1

    for job in applications:
        print(f"\nApplication {count}")
        print("-" * 30)
        print("Company :", job["Company"])
        print("Role    :", job["Role"])
        print("Location:", job["Location"])
        print("Date    :", job["Date"])
        print("Status  :", job["Status"])
        count += 1

    print()


def search_application():
    company = input("\nEnter Company Name to Search: ")

    found = False

    for job in applications:
        if job["Company"].lower() == company.lower():
            print("\nApplication Found")
            print("-" * 30)
            print("Company :", job["Company"])
            print("Role    :", job["Role"])
            print("Location:", job["Location"])
            print("Date    :", job["Date"])
            print("Status  :", job["Status"])
            found = True

    if not found:
        print("No application found.\n")


def update_status():
    company = input("\nEnter Company Name: ")

    found = False

    for job in applications:
        if job["Company"].lower() == company.lower():
            print("Current Status:", job["Status"])
            new_status = input("Enter New Status: ")
            job["Status"] = new_status
            print("Status Updated Successfully!\n")
            found = True

    if not found:
        print("Application not found.\n")


def delete_application():
    company = input("\nEnter Company Name to Delete: ")

    found = False

    for job in applications:
        if job["Company"].lower() == company.lower():
            applications.remove(job)
            print("Application Deleted Successfully!\n")
            found = True
            break

    if not found:
        print("Application not found.\n")


while True:

    print("=" * 50)
    print("1. Add Application")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Update Status")
    print("5. Delete Application")
    print("6. Exit")
    print("=" * 50)

    choice = input("Enter your choice: ")

    if choice == "1":
        add_application()

    elif choice == "2":
        view_applications()

    elif choice == "3":
        search_application()

    elif choice == "4":
        update_status()

    elif choice == "5":
        delete_application()

    elif choice == "6":
        print("\nThank you for using Job Application Tracker!")
        break

    else:
        print("\nInvalid Choice! Please try again.\n")

        