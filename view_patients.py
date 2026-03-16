def view_all_patients(patients):
    if not patients:
        print("No patients found.")
        return

    print("\nID | Name | Age | Gender | Blood Type | Phone | Ailment")
    print("-" * 60)

    for p in patients:
        print(f"{p['id']} | {p['name']} | {p['age']} | {p['gender']} | {p['blood_type']} | {p['phone']} | {p['ailment']}")