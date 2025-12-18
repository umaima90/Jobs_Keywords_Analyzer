import streamlit as st
import nltk
from nltk.corpus import stopwords
import re
from collections import Counter
import matplotlib.pyplot as plt


nltk.download('stopwords')


stop_words = set(stopwords.words('english'))


st.title("Jobs Keywords Analyzer")
st.write("Paste any Job Description or Requirement paragraph below: ")

text_input = st.text_area("Job Description", height=200)
top_n = st.sidebar.slider("Number of top keywords", 5, 20, 10)

if text_input:
    words = re.findall(r'\b[a-zA-Z]+\b', text_input.lower())
    
    filtered_words = [w for w in words if w not in stop_words]
    
    counter = Counter(filtered_words)
    common = counter.most_common(top_n)
    
    st.subheader("Top Keywords")
    for word, freq in common:
        st.write(f"{word}: {freq}")
    
    labels, values = zip(*common)
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    plt.xticks(rotation=45)
    st.pyplot(fig)
    
print("Stopwords loaded:", len(stop_words))
print("Sample stopwords:", list(stop_words)[:20])
