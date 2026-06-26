class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    def display(self):
        print("\n Patient details")
        print("patient_id:", self.patient_id)
        print("name:", self.name)
        print("age:", self.age)
        print("disease:", self.disease)
        print("-" * 40)

class HospitalManagementSystem:
    def __init__(self):
        self.patients = []

    def add_patient(self):
        patient_id = int(input("enter patient id:"))
        name = input("enter patient name:")
        age = int(input("enter patient age:"))
        disease = input("enter disease:")
        patient = Patient(patient_id, name, age, disease)
        self.patients.append(patient)
        print("patient added sucessfully.")

    def display_patient(self):
        if len(self.patients) == 0:
            print("no patient records found.")
        else:
            for patient in self.patients:
                patient.display()

    def search_patient(self):
        patient_id = int(input("enter patient id to search:"))
        for patient in self.patients:
            if patient.patient_id == patient_id:
                patient.display()
                return
        print("patient not found")

    def update_disease(self):
        patient_id = int(input("enter patient id to update diseas:"))
        for patient in self.patients:
            if patient.patient_id == patient_id:
                 new_disease = input("enter new disease:")
                 patient.disease = new_disease
                 print("disease updated sucessfully.")
                 return
        print("patient not found.")

    def delete_patient(self):
        patient_id = int(input("enter patient id to delete patient record."))
        for patient in self.patients:
            if patient.patient_id == patient_id:
                self.patients.remove(patient)
                print("patient record deleted sucessfully.")
                return
        print("patient not found.")  

hms = HospitalManagementSystem()

while True:
    print("\n---------HOSPITAL MANAGEMENT SYSTEM----------")
    print("1. add patient")
    print("2. display patient")
    print("3. search patient")
    print("4. update disease")
    print("5. delete patient record")
    print("6. exit")

    choice = input("enter your choice:")

    if choice == "1":
        hms.add_patient()

    elif choice == "2":
        hms.display_patient()

    elif choice == "3":
        hms.search_patient()

    elif choice == "4":
        hms.update_disease()

    elif choice == "5":
        hms.delete_patient()

    elif choice == "6":
        print("Thank you")

    else:
        print("invalid choice, please try again.")               



            

