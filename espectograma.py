import numpy as np
import matplotlib.pyplot as plt
import librosa
from pathlib import Path

# --- CONFIGURATION ---
SOURCE_ROOT = Path("dataset")
OUTPUT_ROOT = Path("spectrograms")
VOWELS = ['a', 'e', 'i', 'o', 'u']

# Optimized for short clips (1s)
N_FFT = 1024       # Reduced from 2048 for better resolution on short clips
HOP_LENGTH = 256   # More overlap for smoother images
WINDOW = np.hanning(N_FFT)

def process_short_audio(file_path, save_path):
    try:
        # Load audio (sr=None keeps original sample rate)
        y, sr = librosa.load(file_path, sr=None)
        
        # Safety check: if audio is shorter than N_FFT, pad it with zeros
        if len(y) < N_FFT:
            y = np.pad(y, (0, N_FFT - len(y)), mode='constant')
            
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return

    # 1. STFT Calculation
    n_frames = 1 + int((len(y) - N_FFT) / HOP_LENGTH)
    stft_matrix = np.zeros((N_FFT // 2 + 1, n_frames), dtype=np.complex64)

    for t in range(n_frames):
        start = t * HOP_LENGTH
        end = start + N_FFT
        fragmento = y[start:end]
        stft_matrix[:, t] = np.fft.fft(fragmento * WINDOW)[:N_FFT // 2 + 1]

    # 2. Convert to Decibels
    spectrogram_db = 20 * np.log10(np.abs(stft_matrix) + 1e-6) 

    # 3. Save as Dataset-Ready Image
    # No axes, no labels, just the data
    plt.figure(figsize=(5, 5)) 
    plt.imshow(spectrogram_db, aspect='auto', origin='lower', cmap='inferno')
    plt.axis('off') 
    
    # Use bbox_inches='tight' and pad_inches=0 to remove all white space
    plt.savefig(save_path, dpi=100, bbox_inches='tight', pad_inches=0)
    plt.close()

def main():
    print(f"Scanning {SOURCE_ROOT}...")
    
    for vowel in VOWELS:
        input_dir = SOURCE_ROOT / vowel
        output_dir = OUTPUT_ROOT / vowel
        
        if not input_dir.exists():
            continue
            
        output_dir.mkdir(parents=True, exist_ok=True)
        files = list(input_dir.glob("*.*"))
        
        print(f"Processing '{vowel}': {len(files)} files found.")
        
        for audio_path in files:
            save_path = output_dir / (audio_path.stem + ".png")
            process_short_audio(audio_path, save_path)

    print("\nBatch processing complete!")

if __name__ == "__main__":
    main()