import os

from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename


upload_bp = Blueprint("upload", __name__)


ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@upload_bp.post("/")
def upload_image():

    print("FILES:", request.files)
    print("FORM:", request.form)

    if "image" not in request.files:
        return jsonify({
            "error": "No image provided"
        }), 400


    image = request.files["image"]


    if image.filename == "":
        return jsonify({
            "error": "No selected image"
        }), 400


    if not allowed_file(image.filename):
        return jsonify({
            "error": "Invalid file type"
        }), 400


    filename = secure_filename(image.filename)


    upload_folder = current_app.config["UPLOAD_FOLDER"]

    # create uploads folder if it does not exist
    os.makedirs(upload_folder, exist_ok=True)


    path = os.path.join(
        upload_folder,
        filename
    )


    image.save(path)


    return jsonify({
        "image_url": filename
    }), 201