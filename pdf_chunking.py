import fitz

def split_chunks(text,chunk_size=500, overlap=50):
    chunks=[]
    start=0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def extract_text(pdf_path):
    doc=fitz.open(pdf_path)
    text=""
    for page in doc:
        text += page.get_text()
    return text

text= extract_text("28pynotes.pdf")
print(text[:500]) # prints first 500 characters

chunks = split_chunks(text)
print("Total chunks:", len(chunks))
print("First chunks:\n", chunks[0]) 

