import json
import os

CATS_FILE = "cats.json"

def load_cats():
    if os.path.exists(CATS_FILE):
        with open(CATS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_cats(cats):
    with open(CATS_FILE, "w", encoding="utf-8") as f:
        json.dump(cats, f, ensure_ascii=False, indent=2)

def add_cat(cats, name, age, breed, gender):
    cat = {"name": name, "age": age, "breed": breed, "gender": gender}
    cats.append(cat)
    save_cats(cats)

def remove_cat(cats, name):
    new_list = [c for c in cats if c["name"].lower() != name.lower()]
    save_cats(new_list)
    return new_list
