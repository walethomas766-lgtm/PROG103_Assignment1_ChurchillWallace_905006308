# --- Constants ---
MAX_PATIENTS = 50
CLINIC_NAME = "Sierra Leone Community Clinic"

# --- Global Variables ---
queue = []
served = []
patient_count = 0


# ============================================================
# FUNCTION 1: Display the main menu
# ============================================================
def display_menu():
    print("\n" + "=" * 50)
    print(f"   Welcome to {CLINIC_NAME}")
    print("      QUEUE MANAGEMENT SYSTEM")
    print("=" * 50)
    print("  1. Register New Patient")
    print("  2. Serve Next Patient")
    print("  3. View Current Queue")
    print("  4. View Served Patients")
    print("  5. Search Patient")
    print("  6. Exit")
    print("=" * 50)


# ============================================================
# FUNCTION 2: Register a new patient
# ============================================================
def register_patient():
    global patient_count

    if len(queue) >= MAX_PATIENTS:
        print("\n[!] Queue is full. Cannot register more patients.")
        return

    print("\n--- Register New Patient ---")

    name = input("Enter patient name: ").strip()
    age = int(input("Enter patient age: "))
    complaint = input("Enter main complaint: ").strip()

    if age >= 65:
        priority = "HIGH (Elderly)"
    elif age <= 5:
        priority = "HIGH (Child)"
    else:
        priority = "NORMAL"

    patient_count += 1

    patient = {
        "id": patient_count,
        "name": name,
        "age": age,
        "complaint": complaint,
        "priority": priority
    }

    if "HIGH" in priority:
        queue.insert(0, patient)
        print(f"\n[✓] {name} registered with HIGH PRIORITY (placed at front of queue).")
    else:
        queue.append(patient)
        print(f"\n[✓] {name} registered. Queue number: {len(queue)}")


# ============================================================
# FUNCTION 3: Serve the next patient
# ============================================================
def serve_next_patient():
    if len(queue) == 0:
        print("\n[!] No patients in the queue.")
        return

    patient = queue.pop(0)
    served.append(patient)

    print("\n--- Serving Patient ---")
    print(f"  Name      : {patient['name']}")
    print(f"  Age       : {patient['age']}")
    print(f"  Complaint : {patient['complaint']}")
    print(f"  Priority  : {patient['priority']}")
    print(f"\n[✓] {patient['name']} has been served. Remaining in queue: {len(queue)}")


# ============================================================
# FUNCTION 4: View current queue
# ============================================================
def view_queue():
    if len(queue) == 0:
        print("\n[!] The queue is currently empty.")
        return

    print("\n--- Current Queue ---")
    print(f"{'No.':<5} {'Name':<20} {'Age':<5} {'Priority':<20} {'Complaint'}")
    print("-" * 65)

    for i, patient in enumerate(queue):
        print(f"{i+1:<5} {patient['name']:<20} {patient['age']:<5} {patient['priority']:<20} {patient['complaint']}")

    print(f"\nTotal patients waiting: {len(queue)}")


# ============================================================
# FUNCTION 5: View served patients
# ============================================================
def view_served():
    if len(served) == 0:
        print("\n[!] No patients have been served yet.")
        return

    print("\n--- Served Patients ---")
    print(f"{'No.':<5} {'Name':<20} {'Age':<5} {'Complaint'}")
    print("-" * 50)

    for i, patient in enumerate(served):
        print(f"{i+1:<5} {patient['name']:<20} {patient['age']:<5} {patient['complaint']}")

    print(f"\nTotal patients served: {len(served)}")


# ============================================================
# FUNCTION 6: Search for a patient
# ============================================================
def search_patient():
    search_name = input("\nEnter patient name to search: ").strip().lower()
    found = False

    for patient in queue:
        if search_name in patient['name'].lower():
            print(f"\n[FOUND in Queue] Name: {patient['name']} | Age: {patient['age']} | Priority: {patient['priority']}")
            found = True

    for patient in served:
        if search_name in patient['name'].lower():
            print(f"\n[FOUND - Already Served] Name: {patient['name']} | Age: {patient['age']}")
            found = True

    if not found:
        print("\n[!] Patient not found.")


# ============================================================
# MAIN PROGRAM
# ============================================================
def main():
    print("\n[System Starting...]")

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            register_patient()
        elif choice == "2":
            serve_next_patient()
        elif choice == "3":
            view_queue()
        elif choice == "4":
            view_served()
        elif choice == "5":
            search_patient()
        elif choice == "6":
            print("\n[✓] Thank you for using the Clinic Queue Management System. Goodbye!\n")
            break
        else:
            print("\n[!] Invalid choice. Please enter a number between 1 and 6.")


main()