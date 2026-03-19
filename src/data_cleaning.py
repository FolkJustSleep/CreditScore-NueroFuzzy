import pandas as pd

DATA_PATH = "dataset/bank.csv"

def load_data(path=DATA_PATH):
    """Load the dataset from the specified path."""
    try:
        data = pd.read_csv(path, sep=";")
        print("Data loaded successfully.")
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
    
def clean_data(data):
    """Clean the dataset by handling missing values and encoding categorical variables."""
    data = data.dropna()
    print("Data cleaned successfully.")
    return data
    
def filter_data(data):
    """Filter the dataset based on a specific column and value."""
    filtered_data = data[(data["job"] == "unemployed") | (data["job"] == "technician") | (data["job"] =="blue-collar")]
    print(f"Data filtered by job = unemployed, technician, or blue-collar.")
    return filtered_data


if __name__ == "__main__":
    data = load_data()
    if data is not None:
        cleaned_data = clean_data(data)
        filtered_data = filter_data(cleaned_data)
        filtered_data.to_csv("dataset/filtered_bank.csv", index=False)