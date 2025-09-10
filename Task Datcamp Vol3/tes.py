import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report


df = pd.DataFrame({
    'Pesan': ["saya senang bermain game", "saya tidak suka hujan"],
    'label': [1, 0]
})

data_baru = pd.DataFrame({
    'Pesan': ["saya benci dengan helcurt", "saya sangat suka nonton anime"],  
    'label': [0, 1]
})

# Gabungkan data
df = pd.concat([df, data_baru], ignore_index=True)

# TF-IDF vektorisasi
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['Pesan'])  
y = df['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Model Naive Bayes
model = MultinomialNB()
model.fit(X_train, y_train)

# Evaluasi
y_pred = model.predict(X_test)
print("\n=== Hasil Evaluasi Model ===")
print(classification_report(y_test, y_pred))

# Prediksi data baru
pesan_uji = ["saya sangat suka dengan coding", "debugging tai ayam"]
X_baru = vectorizer.transform(pesan_uji)
prediksi = model.predict(X_baru)

print("\n=== Prediksi Pesan Baru ===")
for teks, hasil in zip(pesan_uji, prediksi):
    sentimen = "positif" if hasil == 1 else "negatif"
    print(f"'{teks}' => {sentimen}")
