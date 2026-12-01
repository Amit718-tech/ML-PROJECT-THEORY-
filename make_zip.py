
import os
import zipfile

project_path = r"D:\Traffic_Accident_Severity"
zip_path = r"D:\Traffic_Accident_Severity_Submission.zip"

excluded = {
    ".venv",
    "__pycache__",
    ".ipynb_checkpoints",
    ".git"
}

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [d for d in dirs if d not in excluded]

        for file in files:
            full_path = os.path.join(root, file)

            relative_path = os.path.relpath(
                full_path, project_path
            )

            zipf.write(
                full_path,
                os.path.join("Traffic_Accident_Severity", relative_path)
            )

print("PROJECT ZIP CREATED SUCCESSFULLY!")
print("Location:", zip_path)
print("Size:", round(os.path.getsize(zip_path) / (1024 * 1024), 2), "MB")
