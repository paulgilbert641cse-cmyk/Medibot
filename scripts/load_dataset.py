import pandas as pd

# Load the dataset
file_path = r"C:\projhub\Medibot\Disease_symptom_and_patient_profile_dataset.csv"
df = pd.read_csv(file_path)

# Show basic information
print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())
