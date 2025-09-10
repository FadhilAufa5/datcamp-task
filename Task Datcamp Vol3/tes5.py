import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data ={
    'pendapatan': [15,16,17,18,100,110,120,130],
    'pengeluaran': [39,41,44,47,12,15,20,23]
}

df=pd.DataFrame(data)
KMeans = KMeans(n_clusters=2, random_state=42)
KMeans.fit(df)

df['cluster'] = KMeans.labels_

plt.scatter(df['pendapatan'], df['pengeluaran'], c=df['cluster'], cmap='viridis', s=100)
plt.xlabel('pendapatan')
plt.ylabel('pengeluaran')
plt.title('Cluestering pelanggan')
plt.grid(True)
plt.show()