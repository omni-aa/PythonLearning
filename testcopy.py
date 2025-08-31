import os
import shutil

def copy_files_from_list(txt_path, source_dir, target_dir):
    # Ensure target directory exists
    os.makedirs(target_dir, exist_ok=True)

    # Read file names from txt file
    with open(txt_path, 'r') as f:
        filenames = [line.strip() for line in f if line.strip()]

    copied = 0
    missing = []

    # Copy matching files
    for filename in filenames:
        source_file = os.path.join(source_dir, filename)
        if os.path.exists(source_file):
            shutil.copy2(source_file, target_dir)
            print(f"[+] Copied: {filename}")
            copied += 1
        else:
            print(f"[!] Missing: {filename}")
            missing.append(filename)

    print(f"\n[✓] Done. Copied {copied} files.")
    if missing:
        print(f"[!] {len(missing)} files were missing.")

# === USAGE ===
if __name__ == "__main__":
    # EDIT THESE:
    txt_file_path = "files_to_copy.txt"     # Your text file with filenames
    source_directory = "test"      # Directory to copy from
    target_directory = "testdestinationff" # Directory to copy to

    copy_files_from_list(txt_file_path, source_directory, target_directory)
