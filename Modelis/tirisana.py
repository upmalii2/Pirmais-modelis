import pandas as pd

# Šajā CSV kolonnas atdala semikoli, bet decimāldaļas atdala komats.
dati = pd.read_csv("dati/AirQualityUCI.csv", sep=";", decimal=",")
print("Rindas sākumā:", len(dati))

# Faila beigās ir rindas, kurās ir tikai atdalītāji un nav neviena mērījuma.
dati = dati.dropna(how="all")
print("Rindas bez tukšajām rindām:", len(dati))

# Atlasa laiku, piecu sensoru signālus un CO etalonvērtību, izlaižot arī abas tukšās kolonnas.
kolonnas = ["Date", "Time", "PT08.S1(CO)", "PT08.S2(NMHC)", "PT08.S3(NOx)",
            "PT08.S4(NO2)", "PT08.S5(O3)", "CO(GT)"]
dati = dati[kolonnas].copy()

# UCI ar -200 apzīmē trūkstošu mērījumu, tāpēc šo kodu aizstāj ar tukšu vērtību.
dati = dati.replace(-200, float("nan"))

# Salīdzinājumam vajag visus piecus signālus un zināmu CO mērījumu katrā stundā.
dati = dati.dropna().copy()

# Datumu un laiku apvieno, lai dienas sakārtotu hronoloģiski arī gadu mijā.
dati["laiks"] = pd.to_datetime(dati["Date"] + " " + dati["Time"], format="%d/%m/%Y %H.%M.%S")
dati = dati.sort_values("laiks")

# Atsevišķās datuma un laika kolonnas tagad atkārto kolonnas laiks saturu.
dati = dati.drop(columns=["Date", "Time"])
dati.to_csv("tirs.csv", index=False)
print("Rindas beigās:", len(dati))
