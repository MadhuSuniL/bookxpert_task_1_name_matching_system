# Name Matching System

## Overview
The **Name Matching System** is a lightweight web application built with **Streamlit** and powered by **RapidFuzz** for fuzzy string matching.  
This project allows users to input a name and find the closest matching names from a dataset with similarity scores.  

Key highlights:
- Built with **Streamlit** for an interactive UI.
- Uses **RapidFuzz** for efficient and accurate name similarity matching.
- Dataset-driven: reads names from a `Names.txt` file located in `src/data/`.
- Provides a clean **two-column layout**: best match on the left and all other matches in a table on the right.
- Includes **typing animation** for the best match and custom UI styling for a professional look.

---

## Project Structure
```

📂 src
    📂 data
        📄 Names.txt
    🐍 __init__.py
📄 .gitignore
📄 README.md
🐍 app.py
📄 requirements.txt
🐍 structure.py

```

---

## Setup & Installation

### Clone the Repository
```bash
git clone https://github.com/MadhuSuniL/bookxpert_task_1_name_matching_system.git
cd bookxpert_task_1_name_matching_system
````

### Create & Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

* This project does **not require any additional environment variables**.
* Just install dependencies and you’re ready to go.

---

## Running the Application

The main application file is `app.py`. To run the app:

```bash
streamlit run app.py
```

This will start a local Streamlit server and open the **Name Matching System** in your browser.

---

## Usage

1. Enter a name in the input box.
2. The system will:

   * Display the **best matching name with similarity score** (typing animation effect).
   * Show **other top 100 close matches** in a scrollable table.
3. The names are sourced from `src/data/Names.txt`. You can update this file with your own dataset.

---

## 🧪 Sample Input & Output

### Sample Input

```
Priyanka
```

### Sample Output

```
Best Match: Priyanka (Score: 100.0)
Other Matches:
- Priyankan (Score: 94.1176)
- Priyank (Score: 93.3333)
- Riyanka (Score: 93.3333)
...
```

👉 Since the app supports showing many matches (up to 100), you will see a **ranked list of similar names with their similarity scores**.

![Preview](image.png)


---

## 🔄 Matching Logic

This project currently uses **RapidFuzz** for fuzzy string similarity.
However, the logic can be easily swapped or extended using:

* Python’s built-in `difflib.get_close_matches`
* Vector embeddings with cosine similarity (e.g., `sentence-transformers`)
* Search in a Vector DB (e.g., FAISS, Chroma)

This makes the system flexible for future improvements.

---

## Extra Utility

The project also includes `structure.py`:

```bash
python structure.py
```

This will print the **directory structure** of the project.

---

## Tech Stack

* **Python 3.9+**
* **Streamlit** – Interactive UI framework
* **RapidFuzz** – Fast fuzzy string matching
* **Pandas** – For structured tabular display of results

---

## Conclusion

This is a simple yet effective project that demonstrates how to combine **Streamlit** with **RapidFuzz** to build a lightweight **Name Matching System** with a professional UI and dataset-driven approach.