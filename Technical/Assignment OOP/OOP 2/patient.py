
class Patient:
    count = 0

    def __init__(self, patient_id, name, disease, doctor):
        self.patient_id = patient_id
        self.name = name
        self.disease = disease
        self.doctor = doctor
        Patient.count += 1

    def display(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Disease:", self.disease)
        print("Doctor:", self.doctor)
        print("Total Patients:", Patient.count)

    def changeDoctor(self, doctor):
        self.doctor = doctor

    @classmethod
    def createFromString(cls, data):
        patient_id, name, disease, doctor = data.split("-")
        return cls(int(patient_id), name, disease, doctor)


p1 = Patient.createFromString("101-Rahul-Fever-DrSharma")

p1.display()

p1.changeDoctor("Dr Verma")

print("\nAfter Changing Doctor:")
p1.display()