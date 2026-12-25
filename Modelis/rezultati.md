# Ko var secināt no piecu sensoru signāliem?

## Dati un to sagatavošana

Izmantoju [UCI datu kopu Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality). Itālijas pilsētā pie ceļa atradās iekārta ar pieciem gāzu sensoriem. Katrā ierakstā ir vienas stundas vidējie rādījumi. Blakus esošais sertificētais analizators mērīja arī oglekļa monoksīda (CO) koncentrāciju. Šis mērījums ļauj pārbaudīt modeļa atbildi.

CSV failā kolonnas atdala semikoli, bet decimāldaļas atdala komats. Norādīju abus simbolus, lai, piemēram, pirmās rindas vērtību 2,6 programma nolasītu kā skaitli.

No 9 471 rindas 114 bija tukšas. Palika 9 357 ieraksti. Atlasīju datumu, laiku, piecu sensoru signālus un analizatora CO mērījumu. Šajās kolonnās trūkstošos mērījumus apzīmē ar −200. Izņēmu 2 013 nepilnās rindas, jo tajās trūka kāda signāla vai pareizās atbildes. Pārējo vielu mērījumi modelim nav vajadzīgi, tāpēc to trūkuma dēļ rindas neatmetu.

Atlikušās **7 344 rindas** sakārtoju pēc laika. Rezultāts raksturo tikai stundas ar pilniem datiem. Ja sensori biežāk nestrādāja noteiktos apstākļos, šie apstākļi testā var būt pārstāvēti pārāk maz.

## Prognoze un pārbaude

Izvēlējos 3 mg/m³ kā eksperimenta slieksni, lai pārbaudītu, vai modelis spēj atšķirt retāk sastopamos augstākos rādījumus. Šim slieksnim nav piešķirta drošības normas nozīme. Klase 1 nozīmē, ka CO sasniedz vai pārsniedz slieksni, klase 0 nozīmē zemāku vērtību.

Lēmumu koks saņem tikai piecus sensoru signālus. No CO(GT) aprēķinu pareizo klasi, tāpēc šo kolonnu nedrīkst dot kokam kā ievadi. Modelis novērtē to pašu stundu. Tas neparedz nākamās stundas rādījumu.

Koku apmācīju ar pirmajām 5 875 rindām. Katra prognoze prasa ne vairāk kā četrus secīgus salīdzinājumus. Pārbaudei atstāju pēdējās 1 469 rindas, sākot ar 2005. gada 28. janvāra plkst. 12.00. Šādi pārbaudu, kā agrāk apgūtie noteikumi darbojas vēlāk.

| Metode | Pareizas atbildes | Precizitāte |
| --- | ---: | ---: |
| Vienmēr izvēlas treniņā biežāko klasi 0 | 1 191 no 1 469 | 81,08 % |
| Lēmumu koks | 1 371 no 1 469 | 93,33 % |

Koks pārspēja bāzes līniju par **12,25 procentpunktiem**. Bāzes līnija palaida garām visas 278 stundas, kad CO sasniedza slieksni.

| Analizatora mērījums | Modelis prognozē 0 | Modelis prognozē 1 |
| --- | ---: | ---: |
| Zem 3 mg/m³ | 1 164 | 27 |
| Vismaz 3 mg/m³ | 71 | 207 |

Koks atklāja 207 no 278 slieksni sasniegušajām stundām jeb 74,46 %. Tātad pat ar augstu kopējo precizitāti tas palaida garām aptuveni katru ceturto šādu stundu.

## Rīcība un kļūdu sekas

Ja modelis prognozētu 1, sistēma pievienotu attiecīgo stundu tehniķa pārbaudes sarakstam. Tehniķis pārbaudītu tās pašas stundas neatkarīgā analizatora rādījumu.

- **Nepamatota trauksme (27 reizes).** Tehniķis velti tērētu laiku pārbaudei. Bieži lieki paziņojumi varētu mazināt uzmanību pret nākamajiem brīdinājumiem.
- **Nepamanīts gadījums (71 reizi).** Stunda ar paaugstinātu rādījumu nenonāktu pārbaudes sarakstā. Ja šādas stundas atkārtotos, tehniķis varētu novēloti pamanīt ilgstošu piesārņojuma pieaugumu.

Šajā darbplūsmā nepamanīts gadījums ir sliktāks, jo lieku brīdinājumu var pārbaudīt un aizvērt, bet izlaistam gadījumam pārbaude var vispār nenotikt.

**Modeli nedrīkst izmantot, lai automātiski atslēgtu CO signalizāciju.** Tas kļūdījās 71 slieksni sasniegušā stundā, un stundas vidējā vērtība var slēpt īsu koncentrācijas kāpumu. Dati iegūti vienā āra novērojumu vietā.

## Pašvērtējums

Man izdevās sagatavot sensoru datus un parādīt, cik daudz pareizo atbilžu modelis dod papildus bāzes līnijai.
Man neizdevās atklāt 71 no 278 gadījumiem, kad koncentrācija sasniedza izvēlēto slieksni.
Nākamreiz treniņa datos atvēlētu atsevišķu pārbaudes periodu un salīdzinātu dažādus koka dziļumus, lai samazinātu nepamanīto gadījumu skaitu.
