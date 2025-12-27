import shutil
from pathlib import Path

# --- CONFIGURATION ---
SOURCE_DIR = "short_audios"
BASE_DATASET_DIR = "dataset"
VOWELS = ['a', 'e', 'i', 'o', 'u']
# ---------------------

def sort_by_syllable():
    source_path = Path(SOURCE_DIR)
    
    if not source_path.exists():
        print(f"Error: {SOURCE_DIR} folder not found.")
        return

    print(f"--- Sorting files by syllable prefix ---")

    count = 0
    for file_item in source_path.iterdir():
        if file_item.is_file():
            name = file_item.name.lower()
            
            # Look for the vowel specifically in the first 2-3 characters
            # This handles "ha_1", "ma_1", "he_1", etc.
            found_vowel = None
            
            # We check the first few characters for a vowel match
            # Specifically looking at the syllable (ha, ma, he, etc.)
            prefix = name[:3] # Looks at "ha_", "ma_", "he_", etc.
            
            for v in VOWELS:
                if v in prefix:
                    found_vowel = v
                    break
            
            if found_vowel:
                target_dir = Path(BASE_DATASET_DIR) / found_vowel
                target_dir.mkdir(parents=True, exist_ok=True)
                
                shutil.copy2(file_item, target_dir / file_item.name)
                print(f"Copied {file_item.name} -> {found_vowel}/")
                count += 1
            else:
                print(f"Skipped {file_item.name} (No vowel found in prefix)")

    print(f"\nDone! Processed {count} files.")

if __name__ == "__main__":
    sort_by_syllable()