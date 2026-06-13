import datetime
import json
import os
import shutil

class ClinicApp:
    def create_backup(self):
        os.makedirs("backups", exist_ok=True)

        timestamp = datetime.datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%S"
        )

        filepath = os.path.abspath(f"backups/data_{timestamp}.json")
        shutil.copy("data.json", filepath)
        return filepath
    def add_patient(
        self,
        name,
        age,
        phone_number,
        injury,
        injury_cause,
        photo=None
    ):
        with open("data.json") as f:
            data = json.load(f)

        last_id = data.get("last_patient_id", 0)

        new_id = last_id + 1

        data["last_patient_id"] = new_id

        patient = {
            "patient_id": f"PAT-{new_id:05d}",
            "name": name,
            "age": age,
            "phone_number": phone_number,
            "injury": injury,
            "injury_cause": injury_cause,
            "photo": photo,
            "recorded_at": datetime.datetime.now().strftime(
                "%Y-%m-%d %I:%M %p"
            )
        }

        data["patients"].append(patient)

        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)

    def remove_patient(self, patient_id):
        with open("data.json") as f:
            data = json.load(f)

        data["patients"] = [
            patient
            for patient in data["patients"]
            if patient["patient_id"] != patient_id
        ]

        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)

    def show_patient(self, patient_id):
        with open("data.json") as f:
            data = json.load(f)

        for patient in data["patients"]:
            if patient["patient_id"] == patient_id:
                return patient

        return None

    def update_patient(self, patient_id, field, value):
        allowed_fields = [
            "name", "age", "phone_number", "injury", "injury_cause", "photo"
        ]

        if field not in allowed_fields:
            return f"You can only update the {allowed_fields}"

        with open("data.json") as f:
            data = json.load(f)

        for patient in data["patients"]:
            if patient["patient_id"] == patient_id:
                patient[field] = value
                break

        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)