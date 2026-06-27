# ==============================
# Spam Email Detection Project
# ==============================

import os
import string
import nltk
import pandas as pd

from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Download stopwords (only first time)
nltk.download('stopwords')

# ----------------------------
# Load Dataset
# ----------------------------

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "spam.csv")

data = pd.read_csv(csv_path, encoding="latin-1")

# Keep only the required columns
data = data[['v1', 'v2']]

# Rename columns
data.columns = ['label', 'text']

# Convert labels to numeric
data['label'] = data['label'].map({'ham': 0, 'spam': 1})

print("\nDataset Preview:\n")
print(data.head())

print("\nClass Distribution:\n")
print(data['label'].value_counts())

# ----------------------------
# Text Cleaning Function
# ----------------------------

stop_words = set(stopwords.words('english'))

def clean_text(text):
    # Convert to lowercase
    text = str(text).lower()

    # Remove punctuation
    text = ''.join(char for char in text if char not in string.punctuation)

    # Remove stopwords
    words = text.split()
    words = [word for word in words if word not in stop_words]

    return " ".join(words)

# Apply preprocessing
data['clean_text'] = data['text'].apply(clean_text)

# ----------------------------
# TF-IDF Vectorization
# ----------------------------

tfidf = TfidfVectorizer(max_features=5000)

X = tfidf.fit_transform(data['clean_text'])
y = data['label']

# ----------------------------
# Train Test Split
# ----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ----------------------------
# Naive Bayes Model
# ----------------------------

nb_model = MultinomialNB()
nb_model.fit(X_train, y_train)

nb_prediction = nb_model.predict(X_test)

print("\n==============================")
print("Naive Bayes Results")
print("==============================")

print("Accuracy:", accuracy_score(y_test, nb_prediction))
print("\nClassification Report:")
print(classification_report(y_test, nb_prediction))

print("Confusion Matrix:")
print(confusion_matrix(y_test, nb_prediction))

# ----------------------------
# Logistic Regression Model
# ----------------------------

lr_model = LogisticRegression(max_iter=1000)

lr_model.fit(X_train, y_train)

lr_prediction = lr_model.predict(X_test)

print("\n==============================")
print("Logistic Regression Results")
print("==============================")

print("Accuracy:", accuracy_score(y_test, lr_prediction))
print("\nClassification Report:")
print(classification_report(y_test, lr_prediction))

print("Confusion Matrix:")
print(confusion_matrix(y_test, lr_prediction))

# ----------------------------
# Custom Prediction
# ----------------------------

print("\n==============================")
print("Spam Email Detector")
print("==============================")

while True:

    message = input("\nEnter Email (type 'exit' to quit): ")

    if message.lower() == "exit":
        print("Program Closed.")
        break

    cleaned_message = clean_text(message)

    vector = tfidf.transform([cleaned_message])

    prediction = lr_model.predict(vector)

    if prediction[0] == 1:
        print("🚫 Spam Email")
    else:
        print("✅ Not Spam")