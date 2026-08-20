import os
from constants import SUPPORTED_EXTENSIONS

# Scan the folder and return all source code files
def scan_directory(folder_path):

    file_list = []

    for root, folders, files in os.walk(folder_path):

        for file in files:

            extension = os.path.splitext(file)[1]

            if extension in SUPPORTED_EXTENSIONS:

                full_path = os.path.join(root, file)

                file_list.append(full_path)

    return file_list
