from flask import Flask, render_template, request
from azure.storage.blob import BlobServiceClient
import os

app = Flask(__name__)

# Azure Storage connection string (replace placeholder)
AZURE_CONNECTION_STRING = "YOUR_CONNECTION_STRING"
CONTAINER_NAME = "uploads"

blob_service = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)
container = blob_service.get_container_client(CONTAINER_NAME)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    container.upload_blob(name=file.filename, data=file, overwrite=True)
    return f"Uploaded {file.filename} successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
