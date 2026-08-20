import os

# Create a report file
def create_report(result):

    output_folder = "output"

    # Create output folder if it does not exist
    if not os.path.exists(output_folder):
        os.mkdir(output_folder)

    report_file = os.path.join(output_folder, "SourceCodeReport.txt")

    # Open report file and write data
    with open(report_file, "w") as file:

        for filename, description in result:
            file.write(filename + ": " + description + "\n")

    print("Report created successfully.")
