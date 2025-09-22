# import os
# import json
# from flask import request, jsonify
# from werkzeug.utils import secure_filename
# import pyrebase

# # Initialize Firebase
# with open("firebase_config.json") as f:
#     firebase_config = json.load(f)

# firebase = pyrebase.initialize_app(firebase_config)
# db = firebase.database()
# storage = firebase.storage()

# # Helpers – Vertex AI placeholders
# def extract_text_from_pdf(path):
#     return f"[Vertex AI] Extracted text from PDF: {os.path.basename(path)}"

# def extract_text_from_ppt(path):
#     return f"[Vertex AI] Extracted text from PPT: {os.path.basename(path)}"

# def transcribe_video(path):
#     return f"[Vertex AI] Transcribed text from Video: {os.path.basename(path)}"

# def transcribe_audio(path):
#     return f"[Vertex AI] Transcribed text from Audio: {os.path.basename(path)}"

# def parse_google_form(path):
#     return f"[Vertex AI] Parsed Google Form responses from: {os.path.basename(path)}"

# def extract_public_data(url):
#     return f"[Agent Builder] Extracted public data from {url}"

# # Main function
# def extract_data_function(request):
#     """
#     Handle all uploads/URLs separately and return structured extraction.
#     """
#     user_id = request.form.get("user", "anonymous")
#     os.makedirs("uploads", exist_ok=True)
#     extracted_data = {}

#     # PDF
#     if "pdf_file" in request.files:
#         pdf = request.files["pdf_file"]
#         if pdf.filename:
#             path = os.path.join("uploads", secure_filename(pdf.filename))
#             pdf.save(path)
#             extracted_data["pdf"] = extract_text_from_pdf(path)
#             storage.child(f"{user_id}/pdf/{pdf.filename}").put(path)

#     # PPT
#     if "ppt_file" in request.files:
#         ppt = request.files["ppt_file"]
#         if ppt.filename:
#             path = os.path.join("uploads", secure_filename(ppt.filename))
#             ppt.save(path)
#             extracted_data["ppt"] = extract_text_from_ppt(path)
#             storage.child(f"{user_id}/ppt/{ppt.filename}").put(path)

#     # Video pitch
#     if "video_file" in request.files:
#         video = request.files["video_file"]
#         if video.filename:
#             path = os.path.join("uploads", secure_filename(video.filename))
#             video.save(path)
#             extracted_data["video"] = transcribe_video(path)
#             storage.child(f"{user_id}/video/{video.filename}").put(path)

#     # Voice pitch
#     if "voice_file" in request.files:
#         voice = request.files["voice_file"]
#         if voice.filename:
#             path = os.path.join("uploads", secure_filename(voice.filename))
#             voice.save(path)
#             extracted_data["voice"] = transcribe_audio(path)
#             storage.child(f"{user_id}/voice/{voice.filename}").put(path)

#     # Google Form (CSV/JSON)
#     if "form_file" in request.files:
#         form_file = request.files["form_file"]
#         if form_file.filename:
#             path = os.path.join("uploads", secure_filename(form_file.filename))
#             form_file.save(path)
#             extracted_data["google_form"] = parse_google_form(path)
#             storage.child(f"{user_id}/forms/{form_file.filename}").put(path)

#     # LinkedIn Profile
#     linkedin = request.form.get("linkedin_url", "").strip()
#     if linkedin:
#         extracted_data["linkedin"] = extract_public_data(linkedin)

#     # Crunchbase Profile
#     crunchbase = request.form.get("crunchbase_url", "").strip()
#     if crunchbase:
#         extracted_data["crunchbase"] = extract_public_data(crunchbase)

#     # Product Website
#     website = request.form.get("website_url", "").strip()
#     if website:
#         extracted_data["website"] = extract_public_data(website)

#     # Save to Firebase
#     db.child("data_extraction").child(user_id).push(extracted_data)

#     return jsonify({"status": "success", "data": extracted_data})


import os
import json
from flask import request, jsonify
from werkzeug.utils import secure_filename
# import pyrebase  # Not needed for storage now

# Initialize Firebase (only for database, if needed)
with open("firebase_config.json") as f:
    firebase_config = json.load(f)

# firebase = pyrebase.initialize_app(firebase_config)
# db = firebase.database()  # Keep if you want DB usage

# Helpers – Vertex AI placeholders
def extract_text_from_pdf(path):
    return f"[Vertex AI] Extracted text from PDF: {os.path.basename(path)}"

def extract_text_from_ppt(path):
    return f"[Vertex AI] Extracted text from PPT: {os.path.basename(path)}"

def transcribe_video(path):
    return f"[Vertex AI] Transcribed text from Video: {os.path.basename(path)}"

def transcribe_audio(path):
    return f"[Vertex AI] Transcribed text from Audio: {os.path.basename(path)}"

def parse_google_form(path):
    return f"[Vertex AI] Parsed Google Form responses from: {os.path.basename(path)}"

def extract_public_data(url):
    return f"[Agent Builder] Extracted public data from {url}"

# Main function
def extract_data_function(request):
    """
    Handle all uploads/URLs separately and return structured extraction.
    """
    user_id = request.form.get("user", "anonymous")
    base_upload_path = os.path.join("uploads", user_id)
    os.makedirs(base_upload_path, exist_ok=True)

    extracted_data = {}

    # Helper to save file locally
    def save_file(file, folder):
        folder_path = os.path.join(base_upload_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        file_path = os.path.join(folder_path, secure_filename(file.filename))
        file.save(file_path)
        return file_path

    # PDF
    if "pdf_file" in request.files:
        pdf = request.files["pdf_file"]
        if pdf.filename:
            path = save_file(pdf, "pdf")
            extracted_data["pdf"] = extract_text_from_pdf(path)

    # PPT
    if "ppt_file" in request.files:
        ppt = request.files["ppt_file"]
        if ppt.filename:
            path = save_file(ppt, "ppt")
            extracted_data["ppt"] = extract_text_from_ppt(path)

    # Video pitch
    if "video_file" in request.files:
        video = request.files["video_file"]
        if video.filename:
            path = save_file(video, "video")
            extracted_data["video"] = transcribe_video(path)

    # Voice pitch
    if "voice_file" in request.files:
        voice = request.files["voice_file"]
        if voice.filename:
            path = save_file(voice, "voice")
            extracted_data["voice"] = transcribe_audio(path)

    # Google Form (CSV/JSON)
    if "form_file" in request.files:
        form_file = request.files["form_file"]
        if form_file.filename:
            path = save_file(form_file, "forms")
            extracted_data["google_form"] = parse_google_form(path)

    # LinkedIn Profile
    linkedin = request.form.get("linkedin_url", "").strip()
    if linkedin:
        extracted_data["linkedin"] = extract_public_data(linkedin)

    # Crunchbase Profile
    crunchbase = request.form.get("crunchbase_url", "").strip()
    if crunchbase:
        extracted_data["crunchbase"] = extract_public_data(crunchbase)

    # Product Website
    website = request.form.get("website_url", "").strip()
    if website:
        extracted_data["website"] = extract_public_data(website)

    # Save to Firebase DB if needed
    # db.child("data_extraction").child(user_id).push(extracted_data)

    return jsonify({"status": "success", "data": extracted_data})
