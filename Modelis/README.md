# CO līmeņa noteikšana pēc piecu sensoru signāliem

Projekts pārbauda, vai lēmumu koks pēc piecu sensoru rādījumiem var noteikt, vai tās pašas stundas oglekļa monoksīda (CO) vidējā koncentrācija sasniedz 3 mg/m³. Tas ir mācību eksperiments.

## Palaišana

Pārbaudīts ar Python 3.12, pandas 2.2.3 un scikit-learn 1.8.0. Atver termināli mapē, kurā atrodas šis README, un secīgi izpildi komandas.

```bash
python -m pip install pandas==2.2.3 scikit-learn==1.8.0
python tirisana.py
python modelis.py
```

Ja Windows vidē Python palaiž ar `py`, visās komandās aizstāj `python` ar `py`. macOS vidē var izmantot `python3`.

1. [tirisana.py](tirisana.py) nolasa [oriģinālo CSV](dati/AirQualityUCI.csv), parāda rindu skaitu un izveido [tirs.csv](tirs.csv).
2. [modelis.py](modelis.py) apmāca lēmumu koku un salīdzina to ar biežākās klases prognozi. Paredzamā izvade ir `Modelis: 93.33% | Bāzes līnija: 81.08%`.
3. [Rezultātu skaidrojumā](rezultati.md) aprakstītas kļūdas un iespējamā rīcība. [Avotā](dati/AVOTS.txt) norādīta datu izcelsme un licence.
