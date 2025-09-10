from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    "saya suka soto"
    "saya suka jara"
    "saya suka kebab"
]

vectorizer = CountVectorizer()

X= vectorizer.fit_transform(corpus)

print(vectorizer.get_feature_names_out())
print(X.toarray())