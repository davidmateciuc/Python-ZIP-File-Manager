import tkinter as tk
from tkinter import filedialog
from zipfile import ZipFile

def select_files():
    file_paths = filedialog.askopenfilenames(title="Select Files")
    return file_paths

def create_zip(file_paths, output_path):
    with ZipFile(output_path, 'w') as zipf:
        for file in file_paths:
            zipf.write(file, file.split('/')[-1])

def main():
    root = tk.Tk()
    root.withdraw()  # Ascunde fereastra principală Tkinter

    # Selectează fișierele
    file_paths = select_files()
    if not file_paths:
        print("Nu s-au selectat fișiere.")
        return

    # Creează și salvează fișierul ZIP
    output_path = filedialog.asksaveasfilename(defaultextension=".zip", filetypes=[("ZIP files", "*.zip")])
    if not output_path:
        print("Nu s-a specificat o cale pentru fișierul ZIP.")
        return

    create_zip(file_paths, output_path)
    print(f"Fișierul ZIP a fost creat: {output_path}")

if __name__ == "__main__":
    main()
