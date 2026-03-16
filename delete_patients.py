def delete_patient(patients):
    patient_id = input("Enter Patient ID to delete: ")

    for p in patients:
        if p['id'] == patient_id:
            print("Patient record:")
            print(p)

            confirm = input("Are you sure? (yes/no): ")

            if confirm.lower() == "yes":
                patients.remove(p)
                print("Patient deleted.")
            else:
                print("Deletion cancelled.")
            return

    print("Patient not found.")