# Named Entity Recognition (NER) App using spaCy and Streamlit

## Overview
This project demonstrates an end-to-end **Named Entity Recognition (NER)** system built with **Python**, **spaCy**, and **Streamlit**.  
The application identifies and highlights named entities (such as people, organizations, locations, dates, and more) from text data or uploaded files.  
It supports multiple file types, including PDF, Word, and text files, allowing users to explore entity extraction in an intuitive and interactive interface.

---

## Features
- Upload and process multiple file types (`.pdf`, `.docx`, `.txt`)
- Manual text input support
- Entity extraction using spaCy’s `en_core_web_sm` model
- Clean tabular display of extracted entities
- CSV export option for detected entities
- Error handling for invalid, empty, or non-text files
- Works smoothly with large text documents

---

## Tech Stack
- **Python 3.9+**
- **Streamlit** – for the user interface
- **spaCy** – for named entity recognition
- **PyMuPDF (fitz)** – for reading PDF files
- **python-docx** – for reading Word documents
- **pandas** – for structured entity display

---

## Folder Structure
NER_PROJECT/
│
├── app.py # Main Streamlit application
├── ner_utils.py # Utility functions for file reading and entity extraction
├── requirements.txt # List of dependencies
├── README.md # Project documentation
│
├── sample_files/ # Optional sample input files
└── uploads/ # Automatically created for uploaded files

---

## Installation and Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/NER_PROJECT.git
   cd NER_PROJECT
Create and activate a virtual environment

python -m venv venv
venv\Scripts\activate      # On Windows


Install dependencies

pip install -r requirements.txt


Download spaCy model

python -m spacy download en_core_web_sm


Run the app

streamlit run app.py


The app will automatically open in your web browser at http://localhost:8501.

Example Output
Entity	     Label
Elon Musk	 PERSON
Apple Inc.	 ORG
2025	     DATE
New York	 GPE

#Screenshots
![Home Page](image.png)
![after uploading text](image-1.png)
![entity count](image-3.png)
![detected entities](image-4.png)
![error message for invalid text](image-5.png)

Future Improvements

Add support for batch processing multiple files

Highlight entities directly in the text area

Integrate advanced NER models like en_core_web_trf (Transformer-based)

Deploy the app publicly using Streamlit Cloud or Hugging Face Spaces

Author

Sehar Andleeb
BS Artificial Intelligence, University of Kotli
Passionate about building AI-powered NLP applications and intelligent automation systems.

License

This project is released under the MIT License, which allows for open and free use of the source code for learning and development purposes.


---

