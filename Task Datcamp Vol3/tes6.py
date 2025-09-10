import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import networkx as nx
import matplotlib.pyplot as plt

# 1. Data Transaksi Dummy
data = [
    ['Gula', 'Teh', 'Susu'],
    ['Beras', 'Minyak Goreng', 'Gula'],
    ['Gula', 'Teh'],
    ['Beras', 'Telur', 'Minyak Goreng'],
    ['Teh', 'Susu', 'Gula'],
    ['Susu', 'Teh'],
    ['Gula', 'Teh', 'Telur'],
    ['Beras', 'Minyak Goreng', 'Teh'],
    ['Minyak Goreng', 'Gula', 'Teh']
]

# 2. Konversi ke format DataFrame dengan One-Hot Encoding
from mlxtend.preprocessing import TransactionEncoder
import pandas as pd

te = TransactionEncoder()
te_data = te.fit(data).transform(data)
df = pd.DataFrame(te_data, columns=te.columns_)
frequent_itemsets = apriori(df, min_support=0.3, use_colnames=True)

# 4. Association Rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.6)
print("\n=== Association Rules ===")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

# 5. Visualisasi dengan NetworkX
plt.figure(figsize=(12, 8))
G = nx.DiGraph()

for _, row in rules.iterrows():
    for ante in row['antecedents']:
        for cons in row['consequents']:
            G.add_edge(ante, cons, weight=row['confidence'])

pos = nx.spring_layout(G, k=2)
edges, weights = zip(*nx.get_edge_attributes(G, 'weight').items())

nx.draw(
    G, pos, with_labels=True,
    node_color='lightblue', edge_color=weights,
    width=3.0, edge_cmap=plt.cm.Blues,
    arrows=True, font_size=10
)
plt.title("Visualisasi Aturan Asosiasi (Apriori)")
plt.show()
