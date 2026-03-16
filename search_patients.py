def search_patient(patients):
    query = input("Enter Patient ID or Name: ").lower()

    found = False

    for p in patients:
        if query == p['id'].lower() or query in p['name'].lower():
            print("\nPatient Found:")
            print(p)
            found = True

    if not found:
        print("Patient not found.")