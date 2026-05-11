import pandas as pd

def load_data():
    data = pd.read_csv("data/students_data.csv")
    return data

def check_data(data):
    print("\nfirst 5 rows:\n")
    print(data.head())
    print("\ndataset information:\n")
    print(data.info())
    print("\nmissing values:\n")
    print(data.isnull().sum())