import os

def collect_project_code(project_path, output_file='all_project_code.txt'):
    extensions = ['.java', '.xml', '.properties']
    included_files = ['pom.xml', 'application.properties']

    with open(output_file, 'w', encoding='utf-8') as out:
        for root, dirs, files in os.walk(project_path):
            for file in files:
                file_path = os.path.join(root, file)
                if file.endswith(tuple(extensions)) or file in included_files:
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            out.write(f"{file}\n\n")
                            out.write(f.read())
                            out.write("\n\n\n")
                    except Exception as e:
                        print(f"Failed to read {file_path}: {e}")

    print(f"✅ All code has been collected into '{output_file}'")

if __name__ == "__main__":
    project_path = input("Enter the full path of your Spring Boot project: ").strip()
    if os.path.isdir(project_path):
        collect_project_code(project_path)
    else:
        print("❌ Invalid path. Please check and try again.")
