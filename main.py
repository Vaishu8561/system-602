from scanner import scan_directory
from analyzer import analyze_file
from reporter import create_report
import os

# Get folder path from user
folder_path = input("Enter source code folder path: ")

# Scan the folder
files = scan_directory(folder_path)

result = []

# Analyze every file
for file in files:

    description = analyze_file(file)

    file_name = os.path.basename(file)

    result.append((file_name, description))

# Create the report
create_report(result)

print("Analysis completed successfully.")
