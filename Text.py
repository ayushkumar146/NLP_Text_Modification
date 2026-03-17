# Step 1: Import libraries
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required datasets (run once)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Step 2: Raw Text
text = "I am going to the market and buying vegetables. I do not like rotten food."

print("Original Text:")
print(text)

# Step 3: Tokenization
tokens = word_tokenize(text)
print("\nAfter Tokenization:")
print(tokens)

# Step 4: Stopwords Removal
stop_words = set(stopwords.words('english'))

# IMPORTANT: keep 'not' (for sentiment)
stop_words.discard('not')

filtered_tokens = [word for word in tokens if word.lower() not in stop_words]

print("\nAfter Stopwords Removal:")
print(filtered_tokens)

# Step 5A: Stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_tokens]

print("\nAfter Stemming:")
print(stemmed_words)

# Step 5B: Lemmatization
lemmatizer = WordNetLemmatizer()

# assuming verbs for simplicity
lemmatized_words = [lemmatizer.lemmatize(word, pos='v') for word in filtered_tokens]

print("\nAfter Lemmatization:")
print(lemmatized_words)
