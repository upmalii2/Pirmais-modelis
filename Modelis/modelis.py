import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

dati = pd.read_csv("tirs.csv")
# Modelim dod tikai sensoru signālus, lai tas neredzētu pareizo atbildi.
X = dati[["PT08.S1(CO)", "PT08.S2(NMHC)", "PT08.S3(NOx)", "PT08.S4(NO2)", "PT08.S5(O3)"]]
# 3 mg/m³ ir šī mācību eksperimenta slieksnis.
y = (dati["CO(GT)"] >= 3).astype(int)

# Pirmie 80 % ierakstu ir treniņam, pēdējie 20 % ir pārbaudei.
robeza = int(len(dati) * 0.8)
X_train, X_test = X.iloc[:robeza], X.iloc[robeza:]
y_train, y_test = y.iloc[:robeza], y.iloc[robeza:]

# Ierobežo koka dziļumu, lai tas neveidotu pārāk daudz sīku noteikumu.
koks = DecisionTreeClassifier(max_depth=4, random_state=42)
koks.fit(X_train, y_train)
prognozes = koks.predict(X_test)

# Arī bāzes līnija drīkst izmantot tikai treniņa datos uzzināto.
biezaka = y_train.mode().iloc[0]
bazes_prognozes = [biezaka] * len(y_test)
precizitate = accuracy_score(y_test, prognozes)
baze = accuracy_score(y_test, bazes_prognozes)

print("Treniņš:", len(y_train), "Tests:", len(y_test), "Biežākā klase:", biezaka)
print(f"Modelis: {precizitate:.2%} | Bāzes līnija: {baze:.2%}")
if precizitate > baze:
    print("Modelis pārspēj bāzes līniju.")
else:
    print("Modelis nepārspēj bāzes līniju.")

# Rindās ir patiesās klases, kolonnās ir prognozes, abos virzienos secība ir 0, 1.
print(confusion_matrix(y_test, prognozes, labels=[0, 1]))
