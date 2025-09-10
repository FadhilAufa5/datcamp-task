import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# dataset kecil manual 

data = {
    'message' : [
        'Gratis! dapat kuota 10GB hanya dengan klik link ini',
        'Hai, kamu makan siang bareng nanti?',
        'Selamat, anda menang undian berhadiah, klik sekarang',
        'Jangan Lupa meeting jam 2 siang ya',
        'Paket promo akhir tahun, hanya hari ini',
        'Besok ada kelas tambahan, tolong hadir ya',
        'Transfer uang Rp.500.000 ke rekening ini sekarang juga',
        'Bisa bantu kirim file tugas skripsi?',
        'Dapatkan Cashback 50% untuk pembelian hari ini',
        'Kamu sudah makan?',
    ],
    'label': ['spam','Not','spam','Not','spam','Not','spam','Not','spam','Not']
}

df = pd.DataFrame(data)

df['label'] = df['label'].map({'Not': 0, 'spam':1})
X_train, X_test, y_train, y_test = train_test_split(df['message'], df['label'], test_size=0.2, random_state=42)

vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

y_pred = model.predict(X_test_vec)
print("Akurasi :", accuracy_score(y_test, y_pred))
print("/nClassification", classification_report(y_test, y_pred))
