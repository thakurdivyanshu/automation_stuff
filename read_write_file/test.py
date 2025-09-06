
import pandas as pd

# Function to convert Excel to Parquet
def excel_to_parquet(excel_file_path, parquet_file_path):
    # Read the Excel file
    df = pd.read_excel(excel_file_path)
    print(df)  # Display the contents of the Excel file
    # Write to a Parquet file
    df.to_parquet(parquet_file_path, engine='pyarrow')

# Example usage
excel_to_parquet('/Users/divyanshuthakur/Downloads/file_example_XLS_10.xls',
                 '/Users/divyanshuthakur/Downloads/output.parquet')