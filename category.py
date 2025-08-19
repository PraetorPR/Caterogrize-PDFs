import os
import shutil
from pathlib import Path
import re
import fitz  #PyMuPDF
from prettytable import PrettyTable

#Set your folder path here
base_dir = Path(r"C:\XXXX\XXXXX")

#Define categories and keyword matches
categories = {
    "Fantasy": ["dnd", "pathfinder", "osr", "forgotten realms", "dragonlance", "greyhawk", "faerun", "elf", "orc", "cairn"],
    "SciFi": ["starfinder", "traveller", "cyberpunk", "mothership", "alien", "star wars", "star trek", "mech", "mars"],
    "Horror": ["cthulhu", "lovecraft", "vampire", "werewolf", "mummy", "ghost", "dead", "haunting", "unknown arm"],
    "PostApoc": ["mutant", "wasteland", "after the bomb", "gamma world", "nuked", "fallout", "deadlands"],
    "Modern": ["espionage", "thriller", "urban", "conspiracy", "agents", "covert", "supernatural"],
    "Superhero": ["mutants and masterminds", "supers", "hero system", "masks", "vigilante", "cape"],
}

#Categorization function
def categorize_pdf(filename, filepath):
    lower_name = filename.lower()
    for category, keywords in categories.items():
        for kw in keywords:
            if re.search(rf"\b{re.escape(kw)}\b", lower_name):
                return category

    #Try content-based categorization
    try:
        with fitz.open(filepath) as doc:
            text = ""
            for page in doc[:2]:  # Read first two pages
                text += page.get_text()
        text = text.lower()
        for category, keywords in categories.items():
            for kw in keywords:
                if kw in text:
                    return category
    except Exception as e:
        print(f"Could not read '{filename}': {e}")

    return "Other"


pdf_files = list(base_dir.glob("*.pdf"))
moved_files = []

for pdf in pdf_files:
    category = categorize_pdf(pdf.stem, pdf)
    target_folder = base_dir / category
    target_folder.mkdir(exist_ok=True)
    target_path = target_folder / pdf.name
    shutil.move(str(pdf), str(target_path))
    moved_files.append((pdf.name, category))

#Print summary using PrettyTable
if moved_files:
    table = PrettyTable()
    table.field_names = ["Filename", "Category"]
    for filename, category in moved_files:
        table.add_row([filename, category])
    print("\n Summary of Moved PDFs:")
    print(table)
else:
    print("No PDF files found in the specified directory.")
