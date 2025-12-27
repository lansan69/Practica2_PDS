import shutil
from pathlib import Path

# --- CONFIGURATION ---
SOURCE_DIR = "short_audios"
BASE_DATASET_DIR = "dataset2"
VOWELS = ['a', 'e', 'i', 'o', 'u']
# ---------------------

def sort_by_vowels():
    source_path = Path(SOURCE_DIR)
    
    if not source_path.exists():
        print(f"Error: {SOURCE_DIR} directory not found.")
        return

    print(f"--- Sorting files from {SOURCE_DIR} into dataset folders ---")

    files_processed = 0

    for file_item in source_path.iterdir():
        if file_item.is_file():
            # Convert name to lowercase to catch 'A' or 'a'
            filename_lower = file_item.name.lower()
            
            # Check for each vowel
            for vowel in VOWELS:
                if vowel in filename_lower:
                    # Define and create target directory (e.g., dataset/a)
                    target_dir = Path(BASE_DATASET_DIR) / vowel
                    target_dir.mkdir(parents=True, exist_ok=True)
                    
                    # Move the file
                    try:
                        shutil.move(str(file_item), str(target_dir / file_item.name))
                        print(f"Moved '{file_item.name}' -> {vowel}/")
                        files_processed += 1
                        # Break after first vowel match to avoid moving the same file twice
                        # If a file has 'a' and 'e', it goes to 'a'
                        break 
                    except Exception as e:
                        print(f"Error moving {file_item.name}: {e}")

    print(f"\nFinished! Organized {files_processed} files.")

if __name__ == "__main__":
    sort_by_vowels()