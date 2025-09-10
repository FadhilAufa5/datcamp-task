
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# Data
data = {
    'jam_belajar': [1, 2, 3, 4, 5, 6, 7, 8, 9],
    'nilai_ujian': [50, 80, 90, 75, 89, 95, 85, 40, 20]
}
df = pd.DataFrame(data)

# Fitur dan target
X = df[['jam_belajar']]
y = df[['nilai_ujian']]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Prediksi
jam_baru = [[10]]
prediksi = model.predict(jam_baru)
print(f"Prediksi nilai ujian untuk jam 8 belajar: {prediksi[0][0]:.2f}")

# Visualisasi
plt.scatter(X, y, color='yellow')
plt.plot(X, model.predict(X), color='blue')
plt.xlabel('Jam Belajar')
plt.ylabel('Nilai Ujian')
plt.title('Regresi Linear: Jam Belajar vs Nilai Ujian')
plt.grid(True)
plt.show()
