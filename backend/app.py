from flask import Flask, request, send_from_directory, jsonify
from convert_pdf import convert_pdf_to_images
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'backend/uploads'
OUTPUT_FOLDER = 'static/images'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    if file.filename.endswith('.pdf'):
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        image_paths = convert_pdf_to_images(filepath, OUTPUT_FOLDER)
        return jsonify({'images': image_paths})

    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    if filename.endswith(('.css', '.js')):
        return send_from_directory('frontend', filename)
    return send_from_directory('static/images', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
