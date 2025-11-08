# app.py
import streamlit as st
import tempfile
import os
from ner_utils import (
    extract_text_from_pdf,
    extract_text_from_docx,
    extract_text_from_txt,
    detect_entities,
)

st.set_page_config(page_title="Named Entity Recognition", layout="wide")

st.title("Named Entity Recognition")
st.write("Upload a PDF, DOCX or TXT file, or type/paste text. The app will extract named entities using spaCy.")

st.sidebar.header("Options")
input_mode = st.sidebar.radio("Input mode", ["Type text", "Upload file"])

text = ""

if input_mode == "Type text":
    text = st.text_area("Enter text here", height=250)
else:
    uploaded_file = st.file_uploader("Upload file (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"])
    if uploaded_file is not None:
        # Save to temporary file then process
        with tempfile.NamedTemporaryFile(delete=False, suffix=uploaded_file.name) as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        # Determine extraction method by extension
        _, ext = os.path.splitext(tmp_path)
        ext = ext.lower()

        if ext == ".pdf":
            text = extract_text_from_pdf(tmp_path)
        elif ext == ".docx":
            text = extract_text_from_docx(tmp_path)
        elif ext == ".txt":
            text = extract_text_from_txt(tmp_path)
        else:
            text = ""

        # Remove temp file
        try:
            os.remove(tmp_path)
        except Exception:
            pass

st.markdown("---")
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Input text")
    if text:
        st.write(text[:5000])  # show first portion for large files
    else:
        st.info("No text available yet. Type text or upload a file and then click 'Detect entities'.")

with col2:
    st.subheader("Actions")
    if st.button("Detect entities"):
        if not text or not text.strip():
            st.warning("Please provide text or upload a readable file before detecting entities.")
        else:
            entities = detect_entities(text)
            if not entities:
                st.warning("No named entities found in the provided text.")
            else:
                st.success(f"Found {len(entities)} entities.")
                # Show a simple table and counts
                labels = [label for _, label in entities]
                counts = {}
                for lab in labels:
                    counts[lab] = counts.get(lab, 0) + 1

                st.subheader("Entity counts")
                st.table(sorted(counts.items(), key=lambda x: x[1], reverse=True))

                st.subheader("Detected entities (sample)")
                # Show first 200 entities for large documents
                for ent_text, ent_label in entities[:200]:
                    st.write(f"{ent_text} — {ent_label}")

                # Optional: provide a downloadable CSV of entities
                if st.button("Download entities as CSV"):
                    import io
                    import csv
                    buffer = io.StringIO()
                    writer = csv.writer(buffer)
                    writer.writerow(["entity_text", "entity_label"])
                    for ent_text, ent_label in entities:
                        writer.writerow([ent_text, ent_label])
                    buffer.seek(0)
                    st.download_button(
                        label="Download CSV",
                        data=buffer.getvalue(),
                        file_name="entities.csv",
                        mime="text/csv",
                    )


