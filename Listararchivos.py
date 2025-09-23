from pathlib import Path

def get_pdfs_in_folder(folder_path: str):
    return list(Path(folder_path).glob("*.pdf"))
