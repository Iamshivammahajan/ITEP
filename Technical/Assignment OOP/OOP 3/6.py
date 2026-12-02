class HospitalStaff:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Doctor(HospitalStaff):
    def duties(self):
        print(self.get_name(), "Treats patients")


class Nurse(HospitalStaff):
    def duties(self):
        print(self.get_name(), "Cares for patients")


class Receptionist(HospitalStaff):
    def duties(self):
        print(self.get_name(), "Manages appointments")


staff = [Doctor("Rahul"), Nurse("Priya"), Receptionist("Amit")]

for s in staff:
    s.duties()