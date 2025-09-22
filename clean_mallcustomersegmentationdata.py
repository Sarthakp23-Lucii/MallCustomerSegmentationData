import pandas as pd
import os

file_path = r"C:\Users\sarthak\Desktop\MallCustomerSegmentationData\Mall_Customers.csv"

if not os.path.exists(file_path):
    print("File not found! Check the path.")
else:
    df = pd.read_csv(file_path)

    print("----- Dataset Info -----")
    print(df.info())
    print("\n----- First 5 Rows -----")
    print(df.head())

    print("\n----- Missing Values -----")
    print(df.isnull().sum())

    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].mean())

    print("\n----- Missing Values After Filling -----")
    print(df.isnull().sum())

    df.drop_duplicates(inplace=True)
    print(f"\n----- Shape After Removing Duplicates: {df.shape} -----")

    df.columns = df.columns.str.lower().str.replace(' ', '_')
    print("\n----- Columns After Standardizing -----")
    print(df.columns)

    print("\n----- Data Types -----")
    print(df.dtypes)

    df.to_csv(r"C:\Users\sarthak\Desktop\MallCustomerSegmentationData\Mall_Customers_cleaned.csv", index=False)
    print("\nCleaned dataset saved successfully!")
