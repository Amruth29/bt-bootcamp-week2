class Patient:
    def __init__(self, name):
        self.name = name


class Ward:
    def __init__(self, ward_no):
        self.ward_no = ward_no
        self.patients = []

    def admit_patient(self, patient):
        self.patients.append(patient)


class Surgeon:
    def __init__(self, name):
        self.name = name
        self.operated_patients = []

    def operate(self, patient):
        self.operated_patients.append(patient)


# Sample usage
ward1 = Ward(101)
p1 = Patient("Arjun")
p2 = Patient("Meera")

ward1.admit_patient(p1)
ward1.admit_patient(p2)

surgeon = Surgeon("Dr. Rao")
surgeon.operate(p1)

print("Total Operated:", len(surgeon.operated_patients))
print("Patients by Surgeon:", [p.name for p in surgeon.operated_patients])
print("Patients in Ward:", [p.name for p in ward1.patients])
