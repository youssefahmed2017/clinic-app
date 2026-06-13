import json
import os
import uuid
from flask import Flask, render_template, request, redirect, send_file
from backend import ClinicApp
from werkzeug.utils import secure_filename

app = Flask(__name__)
clinic = ClinicApp()

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def save_photo(file):
    if not file or not file.filename:
        return None
    ext = os.path.splitext(secure_filename(file.filename))[1].lower()
    filename = f"{uuid.uuid4().hex}{ext}"
    file.save(os.path.join(UPLOAD_FOLDER, filename))
    return filename


@app.get("/")
def home():
    with open("data.json") as f:
        data = json.load(f)
    patients = data.get("patients", [])
    return render_template("index.html", patients=patients)


@app.post("/add-patient")
def add_patient():
    photo_filename = save_photo(request.files.get('photo'))
    clinic.add_patient(
        request.form["name"],
        int(request.form["age"]),
        request.form["phone_number"],
        request.form["injury"],
        request.form["injury_cause"],
        photo_filename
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
    photo_file = request.files.get('photo')
    if photo_file and photo_file.filename:
        fields["photo"] = save_photo(photo_file)
    for field, value in fields.items():
        clinic.update_patient(patient_id, field, value)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
