# azure_smart_file_storage_project
Built a file-upload web application hosted on an Azure Linux VM and integrated with Azure Blob Storage for secure object storage

A simple web-based file upload application hosted on an Azure Virtual Machine, 
using Azure Blob Storage for storing files securely.

## Features
- Web app hosted on Azure VM (Linux)
- File upload capability using Azure Blob Storage SDK
- SAS token-based secure file access
- Basic monitoring enabled through Azure Monitor

## Setup Instructions
1. Replace placeholder Azure Storage details in `app.py`.
2. Deploy the app on an Azure Linux VM.
3. Install dependencies: `pip install -r requirements.txt`
4. Run using: `python app.py`
