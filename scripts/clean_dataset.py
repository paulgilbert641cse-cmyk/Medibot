import pandas as pd

# Load the dataset
file_path = r"C:\projhub\Medibot\Disease_symptom_and_patient_profile_dataset.csv"
df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# Check for duplicates
duplicate_rows = df[df.duplicated()]
print("Number of duplicate rows found:", len(duplicate_rows))

# Remove duplicate rows if any
df = df.drop_duplicates()
print("Dataset shape after removing duplicates:", df.shape)

# Standardize column names (remove spaces, make lowercase)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Check unique values for categorical columns
print("\nUnique values in each column:")
for col in df.columns:
    print(f"{col}: {df[col].unique()}")

# Save the cleaned dataset
clean_file_path = r"C:\projhub\Medibot\Disease_symptom_and_patient_profile_dataset_cleaned.csv"
df.to_csv(clean_file_path, index=False)
print(f"\nCleaned dataset saved as:\n{clean_file_path}")
