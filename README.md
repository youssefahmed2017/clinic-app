# Clinic Patient Manager

A local web app for keeping a clinic’s patient list. Each record stores a name, age, phone number, injury, how the injury happened, an optional photo, and the time it was added. Everything is saved in a JSON file on disk. The app has a single page: a form to add a patient, and a table of the patients already recorded.

The project was uploaded as a zip and left nested under `clinic-app-main/clinic_app/`. This README only describes that layout. No files were moved.

## What you can do in the app

- **Add a patient.** The form asks for a photo (optional), full name, age, phone number, injury, and injury cause. New ids look like `PAT-00010`. The number comes from `last_patient_id` in the data file, so the first patient you add with the file as it is checked in will be `PAT-00010` (that counter is already `9`, and the patient list is empty).
- **Review the list.** The table shows the photo, name, age, phone, injury, cause, and when the record was saved. A badge shows how many patients are stored. Click a photo to open it full screen.
- **Edit a patient.** **Edit** opens a dialog for the same fields, including a replacement photo. The recorded time is left as it was.
- **Remove a patient.** **Remove** asks for confirmation, then deletes that record.
- **Back up the data.** **Backup Now** copies `data.json` and downloads the copy. The file name includes the time, for example `data_2026-12-05_12-00-00.json`.

## How to run it

You need Python 3 and Flask. This repo has no dependency file, so install Flask yourself:

```bash
pip install flask
```

`app.py` reads and writes `data.json` from the current working directory, and Flask loads the page and styles from the folder that contains `app.py`. Start the app from `clinic-app-main/clinic_app/`:

```bash
cd clinic-app-main/clinic_app
python3 app.py
```

If your machine only provides the `python` command, use that instead of `python3`.

The server listens on port **5000** (all interfaces) with Flask’s debug reloader. Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Stop the server with Ctrl+C.

On startup the app creates `static/uploads/` and stores uploaded photos there (a random file name plus the original extension). The first backup creates `backups/` next to `data.json`. Neither folder is in the repository until the app creates it.

## Folder layout

```
.
├── README.md
└── clinic-app-main/                 # unzipped upload, left as uploaded
    └── clinic_app/                  # start the server from here
        ├── app.py                   # Flask app and HTTP routes
        ├── backend.py               # read and write the patient file
        ├── data.json                # the patient list and the last id used
        ├── templates/
        │   └── index.html           # the only page, plus its browser script
        ├── static/
        │   ├── css/
        │   │   └── style.css        # page layout and styles
        │   └── uploads/             # created at startup; patient photos
        └── backups/                 # created by Backup Now; copies of data.json
```

| Path | What it is |
| --- | --- |
| `clinic-app-main/clinic_app/app.py` | Starts Flask and defines the routes: `GET /` (show the page), `POST /add-patient`, `POST /update-patient`, `POST /remove-patient`, and `POST /backup`. |
| `clinic-app-main/clinic_app/backend.py` | `ClinicApp` loads `data.json`, adds, updates, removes, and looks up patients, and copies the file into `backups/`. Updates are limited to name, age, phone number, injury, injury cause, and photo. |
| `clinic-app-main/clinic_app/data.json` | The whole dataset: `{ "patients": [], "last_patient_id": 9 }`. Each patient has `patient_id`, `name`, `age`, `phone_number`, `injury`, `injury_cause`, `photo` (a filename or `null`), and `recorded_at`. |
| `clinic-app-main/clinic_app/templates/index.html` | The page: add form, patient table, edit dialog, and photo lightbox. |
| `clinic-app-main/clinic_app/static/css/style.css` | Styles. Below 860px wide, the form stacks above the table. |

`templates/` and `static/` are Flask’s usual places for HTML and CSS, and they stay next to `app.py`. `uploads/` and `backups/` appear only after you run the app or download a backup.
