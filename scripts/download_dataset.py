import os
import json

# Load the kaggle.json file from your project folder
with open(r"C:\projhub\Medibot\kaggle.json") as f:
    kaggle_creds = json.load(f)

# Set environment variables so Kaggle API can use them
os.environ['KAGGLE_USERNAME'] = kaggle_creds['username']
os.environ['KAGGLE_KEY'] = kaggle_creds['key']

from kaggle.api.kaggle_api_extended import KaggleApi

api = KaggleApi()
api.authenticate()

dataset = "uom190346a/disease-symptoms-and-patient-profile-dataset"

# Download and unzip the dataset in the current folder
api.dataset_download_files(dataset, path='.', unzip=True)

print("Dataset downloaded and extracted.")
