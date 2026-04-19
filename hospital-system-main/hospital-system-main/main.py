class User:
    def __init__(self, user_id, name, password, role):
        self.user_id = user_id
        self.name = name
        self.password = password
        self.role = role

    def login(self):
        print(f"{self.name} logged in as {self.role}")



class Doctor(User):
    def __init__(self, user_id, name, password, specialization):
        super().__init__(user_id, name, password, "Doctor")
        self.specialization = specialization

    def diagnose(self, patient):
        print(f"Doctor {self.name} is diagnosing {patient.name}")

    def prescribe(self, patient, treatment):
        patient.medical_record.append(treatment)
        print(f"Treatment added for {patient.name}")



class Nurse(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, password, "Nurse")

    def record_vitals(self, patient, vitals):
        patient.vitals.append(vitals)
        print(f"Vitals recorded for {patient.name}")



class Receptionist(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, password, "Receptionist")

    def register_patient(self, patient_list, patient):
        patient_list.append(patient)
        print(f"Patient {patient.name} registered")

    def book_appointment(self, appointments, patient, doctor):
        appointments.append((patient.name, doctor.name))
        print(f"Appointment booked for {patient.name} with Dr.{doctor.name}")



class Patient(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, password, "Patient")
        self.medical_record = []
        self.vitals = []

    def view_records(self):
        print(f"Medical Record for {self.name}: {self.medical_record}")
        print(f"Vitals: {self.vitals}")


class Admin(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, password, "Admin")

    def view_all_users(self, users):
        print("\nAll Users:")
        for user in users:
            print(f"{user.name} - {user.role}")



users = []
patients = []
appointments = []


admin = Admin(1, "Omar", "123")
doctor = Doctor(2, "Dr.Ali", "123", "Dermatology")
nurse = Nurse(3, "Nora", "123")
receptionist = Receptionist(4, "Mona", "123")
patient1 = Patient(5, "Ahmed", "123")

users.extend([admin, doctor, nurse, receptionist, patient1])



admin.login()
doctor.login()


receptionist.register_patient(patients, patient1)
receptionist.book_appointment(appointments, patient1, doctor)

nurse.record_vitals(patient1, {"blood_pressure": "120/80", "temperature": "37C"})

doctor.diagnose(patient1)
doctor.prescribe(patient1, "Skin cream")

patient1.view_records()

admin.view_all_users(users)

print("\nAppointments:", appointments)