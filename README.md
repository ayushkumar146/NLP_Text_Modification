# 🧠 NLP Text Preprocessing Pipeline

## 📌 Overview

This project implements a complete Natural Language Processing (NLP) pipeline using Python and NLTK. It demonstrates how raw text is cleaned and transformed into a structured format suitable for machine learning models.

---

## 🚀 Features

* ✅ Tokenization (Sentence & Word)
* ✅ Stopwords Removal (with customization)
* ✅ Stemming (Porter Stemmer)
* ✅ Lemmatization (WordNet Lemmatizer)
* ✅ End-to-end preprocessing pipeline

---

## 🏗️ Pipeline Flow

Raw Text
↓
Tokenization
↓
Stopwords Removal
↓
Stemming / Lemmatization
↓
Processed Output

---

## 📂 Project Structure

```
project/
│── main.py
│── README.md
```

---

## ⚙️ Installation

### 1. Create Virtual Environment (optional but recommended)

```
python -m venv myenv
myenv\Scripts\activate   # Windows
```

### 2. Install Dependencies

```
pip install nltk
```

### 3. Download NLTK Data

Run this once in Python:

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

---

## ▶️ Usage

Run the script:

```
python main.py
```

---

## 🧪 Example

### Input:

```
"I am going to the market and buying vegetables. I do not like rotten food."
```

### Output:

* Tokenized Words
* Filtered Words (Stopwords Removed)
* Stemmed Words
* Lemmatized Words

---

## 🧠 Key Concepts

### 🔹 Tokenization

Splits text into smaller units (words or sentences)

### 🔹 Stopwords Removal

Removes common words like "is", "the", "and" to reduce noise

### 🔹 Stemming

Reduces words to base form (may not be real words)
Example: "programming" → "program"

### 🔹 Lemmatization

Converts words to meaningful root form using dictionary
Example: "going" → "go"

---

## ⚖️ Stemming vs Lemmatization

| Feature  | Stemming         | Lemmatization |
| -------- | ---------------- | ------------- |
| Accuracy | Low              | High          |
| Output   | May be incorrect | Correct word  |
| Speed    | Fast             | Slower        |

---

## 🎯 Use Cases

* Sentiment Analysis
* Chatbots
* Text Classification
* Search Engines
* Text Summarization

---

## ⚠️ Important Notes

* Do not remove important stopwords like "not" in sentiment analysis
* Lemmatization is preferred over stemming for better accuracy

---

## 📌 Future Improvements

* Add POS tagging for better lemmatization
* Integrate machine learning model
* Build a web app using Streamlit

---

## 👨‍💻 Author

Ayush

---
