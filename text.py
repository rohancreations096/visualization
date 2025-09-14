import streamlit as st
from pypdf import PdfReader
from docx import Document
from collections import Counter
import matplotlib.pyplot as plt

st.title("Distinct Text Visualization App")

uploaded_file = st.file_uploader("Upload a PDF or DOCX file", type=['pdf', 'docx'])

def extract_text(file):
    if file.type == "application/pdf":
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = Document(file)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    else:
        return None

if uploaded_file:
    text = extract_text(uploaded_file)
    if not text:
        st.error("Could not extract text from the document.")
    else:
        st.subheader("Extracted Text")
        st.text_area("Text", text, height=300)

        words = text.split()
        if words:
            word_freq = Counter(words)

            # 1. Bar chart - top 10 frequent words
            most_common = word_freq.most_common(10)
            words_top, counts = zip(*most_common)
            plt.figure(figsize=(10,5))
            plt.bar(words_top, counts, color='skyblue')
            plt.xticks(rotation=45)
            plt.xlabel("Words")
            plt.ylabel("Frequency")
            plt.title("Top 10 Most Frequent Words")
            st.pyplot(plt)
            plt.clf()

            # 2. Word cloud
            from wordcloud import WordCloud
            wc = WordCloud(width=800, height=400, background_color='white').generate(text)
            plt.figure(figsize=(10,5))
            plt.imshow(wc, interpolation='bilinear')
            plt.axis('off')
            plt.title("Word Cloud")
            st.pyplot(plt)
            plt.clf()

            # 3. Scatter plot: Word Length vs Frequency
            word_lengths = [len(word) for word in word_freq.keys()]
            frequencies = list(word_freq.values())
            plt.figure(figsize=(10,5))
            plt.scatter(word_lengths, frequencies, alpha=0.6, color='green')
            plt.xlabel("Word Length")
            plt.ylabel("Frequency")
            plt.title("Word Length vs Frequency Scatter Plot")
            st.pyplot(plt)

        else:
            st.info("No words found to visualize.")
