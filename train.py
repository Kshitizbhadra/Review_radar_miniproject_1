import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

print("Booting up the training sequence...")

# 1. LOAD THE MASSIVE DATASET
# pandas reads the CSV file just like opening an Excel sheet
print("Loading CSV file...")
df = pd.read_csv('real_data.csv')

# --- CRITICAL STEP ---
# Datasets from Kaggle have different column names. 
# Open your CSV in Excel or VS Code to see what the top row is called!
# Change 'text' to whatever the review column is named (e.g., 'review_text')
# Change 'label' to whatever the fake/real column is named (e.g., 'target')
text_column_name = 'text_'  # Added the underscore!
label_column_name = 'label' # This one was already correct

# Drop any blank rows just in case the data is messy
df = df.dropna(subset=[text_column_name, label_column_name])

X = df[text_column_name] 
y = df[label_column_name]  

# 2. TURN WORDS INTO NUMBERS
print("Translating thousands of reviews into math (this might take a minute)...")
vectorizer = TfidfVectorizer()
X_numbers = vectorizer.fit_transform(X)

# 3. TRAIN THE AI
print("Training the AI Brain...")
model = MultinomialNB()
model.fit(X_numbers, y)

# 4. SAVE THE NEW, SMARTER BRAIN
# This will overwrite your old 5-review brain with the new genius one!
joblib.dump(model, 'fake_review_model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')

print("\nSuccess! Your massive AI model is trained and saved.")