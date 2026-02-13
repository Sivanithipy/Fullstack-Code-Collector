import os

def collect_react_code(project_path, output_file='all_react_code.txt'):

    target_extensions = ['.js', '.jsx', '.ts', '.tsx', '.css', '.scss']
    target_files = ['package.json', '.env', 'vite.config.js', 'index.html']

    with open(output_file, 'w', encoding='utf-8') as out:

      
        for root, _, files in os.walk(project_path):
            for file in files:
                if file in target_files:
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            out.write(f"\n\n===== {file} =====\n\n")
                            out.write(f.read())
                            out.write("\n\n\n")
                    except Exception as e:
                        print(f"⚠️ Failed to read {file_path}: {e}")

        for root, _, files in os.walk(project_path):
            for file in files:
                if any(file.endswith(ext) for ext in target_extensions):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            out.write(f"\n\n===== {file} =====\n\n")
                            out.write(f.read())
                            out.write("\n\n\n")
                    except Exception as e:
                        print(f"⚠️ Failed to read {file_path}: {e}")

    print(f"\n✅ All React project files have been written to '{output_file}'")


if __name__ == "__main__":
    project_path = input("Enter the full path of your React project: ").strip()
    if os.path.isdir(project_path):
        collect_react_code(project_path)
    else:
        print("❌ Invalid path. Please check and try again.")
