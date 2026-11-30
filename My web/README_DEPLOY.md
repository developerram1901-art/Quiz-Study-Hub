# Quiz & Study Hub — GitHub + Render

## Project features
Original app pages and design have been retained. The Notes Library now reads PDFs from the GitHub-tracked `notes/` folder. Generated downloads, uploads, certificates and SQLite data remain runtime data.

## Run locally (Windows)
```bat
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Add notes
Place PDF files in `notes/`. Example:
```text
notes/
  Class-10/
    AI/
      Unit-1.pdf
      Unit-2.pdf
    Science/
      Chapter-1.pdf
```
Commit the files to GitHub. After Render redeploys, open `https://YOUR-SERVICE.onrender.com/viewer`.

## GitHub upload
1. Extract this ZIP.
2. Create a GitHub repository.
3. Upload the CONTENTS of this extracted project folder (not the outer folder and not the ZIP).
4. Commit changes.
5. Do not upload `.env`, `.venv`, `uploads/`, `certificates/`, database files or private student documents.

## Render deploy
1. Sign in at https://render.com using GitHub.
2. Choose **New → Blueprint** (or create a Web Service and select this repository).
3. Render reads `render.yaml`; review the service and apply/deploy.
4. Confirm `SECRET_KEY` is generated and `DATA_DIR=/var/data`.
5. Open `/health`; it should return JSON with `status: ok`.
6. Open `/viewer` to see PDFs committed under `notes/`.

## Persistent storage
The included `render.yaml` configures a 1 GB Persistent Disk mounted at `/var/data` for SQLite and generated runtime files. Persistent Disk availability and pricing depend on your Render plan. Without persistent storage, runtime-generated certificates/database files may be lost on replacement/redeploy. Notes committed in GitHub are part of the deployed app and are not stored on that disk.

## Important
- Only PDFs are listed in Notes Library.
- New notes require a GitHub commit and successful Render deploy.
- Translation uses public third-party translation services and may be rate-limited.
- Legacy `.ppt` conversion may require LibreOffice; `.pptx` is preferred.
- Scanned/image-only PDFs need OCR, which this project does not currently add.
- The app accepts uploaded files; deploy publicly only if you are comfortable allowing public visitors to use these features.
