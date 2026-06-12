import json
import os
from flask import Flask, render_template, request, redirect, send_file
from backend import ClinicApp

app = Flask(__name__)
clinic = ClinicApp()


@app.get("/")
def home():
    with open("data.json") as f:
        data = json.load(f)
    patients = data.get("patients", [])
    return render_template("index.html", patients=patients)


@app.post("/add-patient")
def add_patient():
    clinic.add_patient(
        request.form["name"],
        int(request.form["age"]),
        request.form["phone_number"],
        request.form["injury"],
        request.form["injury_cause"]
    )
    return redirect("/")


@app.post("/remove-patient")
def remove_patient():
    clinic.remove_patient(request.form["patient_id"])
    return redirect("/")


@app.post("/backup")
def backup():
    filepath = clinic.create_backup()
    return send_file(filepath, as_attachment=True, download_name=os.path.basename(filepath))


@app.post("/update-patient")
def update_patient():
    patient_id = request.form["patient_id"]
    fields = {
        "name": request.form["name"],
        "age": int(request.form["age"]),
        "phone_number": request.form["phone_number"],
        "injury": request.form["injury"],
        "injury_cause": request.form["injury_cause"],
    }
    for field, value in fields.items():
        clinic.update_patient(patient_id, field, value)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
