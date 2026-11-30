# ISM2411 — Python for Business

- **Name:** Giampiero De Libero
- **Semester:** Fall 2026
- **Instructor:** Markum Reed

## Description

This repository holds my coursework for ISM2411. Each module has its own folder with the Python scripts for that week's lab. Starting with Module 8, every assignment is submitted through this repository.

## Modules

- `week07/` — Module 7: reusable pricing functions (`calculate_tax`, `apply_discount`, `final_price`)
- `week10/` — Module 10: inventory list manager using lists and tuples (`inventory.py`)

## How to run

From the repository folder, run a module's script with Python 3, for example:

```
python3 week07/functions.py
python3 week10/inventory.py
```

## Reflection

**1. My commit messages**

```
Initial commit
add .gitignore for Python and OS files
Add reusable pricing functions for tax and discounts
Revise README with course and module details
add lab 8 reflection to README
```

Each commit does one thing, and the message says what it was. Someone reading the history can tell what changed and when without opening the files. It also shows that I set up the repo first (the .gitignore) before adding my own code.

**2. How versioned history changes how I edit a working script**

Since every working version is saved, I'm less afraid to try changes on a script that already works. If an edit breaks something, I can compare it to the last commit or go back to it instead of trying to remember what I changed. That makes me commit small, working steps rather than making many changes at once.

**3. A machine-specific .gitignore entry**

`.DS_Store` is a hidden file that macOS creates in every folder to remember how Finder displays it. It has nothing to do with my code and would differ on every computer, so tracking it would only add noise to the repository.
