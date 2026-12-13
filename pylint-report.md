# Pylint-raportti

Pylint antaa sovelluksen lopullisesta versiosta seuraavan raportin
(komento `pylint *.py`, Pylint 4.2.0):

```
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:26:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:32:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:38:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:44:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:73:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:90:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:97:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:109:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:118:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:123:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:132:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:144:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:157:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:161:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:188:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:209:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:216:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:230:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:237:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:253:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:265:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:290:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:308:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:327:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module classes
classes.py:1:0: C0114: Missing module docstring (missing-module-docstring)
classes.py:5:0: C0116: Missing function or method docstring (missing-function-docstring)
classes.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
classes.py:24:0: C0116: Missing function or method docstring (missing-function-docstring)
classes.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module comments
comments.py:1:0: C0114: Missing module docstring (missing-module-docstring)
comments.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
comments.py:8:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module config
config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module likes
likes.py:1:0: C0114: Missing module docstring (missing-module-docstring)
likes.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
likes.py:7:0: C0116: Missing function or method docstring (missing-function-docstring)
likes.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
likes.py:18:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module seed
seed.py:1:0: C0114: Missing module docstring (missing-module-docstring)
seed.py:14:0: C0103: Constant name "user_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:15:0: C0103: Constant name "workout_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:16:0: C0103: Constant name "comment_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:17:0: C0103: Constant name "like_count" doesn't conform to UPPER_CASE naming style (invalid-name)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:5:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:27:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:34:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:47:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module workouts
workouts.py:1:0: C0114: Missing module docstring (missing-module-docstring)
workouts.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:3:0: R0913: Too many arguments (6/5) (too-many-arguments)
workouts.py:3:0: R0917: Too many positional arguments (6/5) (too-many-positional-arguments)
workouts.py:9:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:13:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:23:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:31:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:31:0: R0913: Too many arguments (6/5) (too-many-arguments)
workouts.py:31:0: R0917: Too many positional arguments (6/5) (too-many-positional-arguments)
workouts.py:37:0: C0116: Missing function or method docstring (missing-function-docstring)
workouts.py:47:0: C0116: Missing function or method docstring (missing-function-docstring)

------------------------------------------------------------------
Your code has been rated at 8.29/10
```

Käydään seuraavaksi läpi raportin ilmoitukset ja perustellaan, miksi niitä ei
ole korjattu.

## Docstring-ilmoitukset

Suurin osa raportin ilmoituksista on seuraavanlaisia:

```
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
```

Ilmoitukset tarkoittavat, että moduuleissa ja funktioissa ei ole
docstring-kommentteja. Sovelluksen kehityksessä on tehty tietoinen päätös,
ettei docstring-kommentteja käytetä. Moduulit ja funktiot on nimetty
kuvaavasti (esim. `comments.get_comments` tai `read_workout_form`), ja
`app.py`-tiedosto on jaettu kommenteilla osiin (apufunktiot, virheenkäsittelijät
sekä reitit tietokohteittain), joten koodin tarkoitus selviää ilman erillisiä
kommentteja.

## Vakion nimi

Raportissa on seuraavat ilmoitukset tiedostosta `seed.py`:

```
seed.py:14:0: C0103: Constant name "user_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:15:0: C0103: Constant name "workout_count" doesn't conform to UPPER_CASE naming style (invalid-name)
```

Pylint tulkitsee moduulin tasolla määritellyt muuttujat vakioiksi, joiden nimet
tulisi kirjoittaa suurilla kirjaimilla. `seed.py` on kuitenkin pieni
testidatan luova skripti eikä osa sovellusta, ja muuttujat kuvaavat luotavan
datan määriä. Pienillä kirjaimilla kirjoitetut nimet ovat tässä luontevia ja
vastaavat kurssimateriaalin esimerkkiä.

## Liian monta parametria

Raportissa on seuraavat ilmoitukset:

```
workouts.py:3:0: R0913: Too many arguments (6/5) (too-many-arguments)
workouts.py:3:0: R0917: Too many positional arguments (6/5) (too-many-positional-arguments)
workouts.py:31:0: R0913: Too many arguments (6/5) (too-many-arguments)
workouts.py:31:0: R0917: Too many positional arguments (6/5) (too-many-positional-arguments)
```

Ilmoitukset koskevat funktioita `add_workout` ja `update_workout`, joilla on
kuusi parametria. Parametrit vastaavat suoraan `workouts`-taulun sarakkeita
(käyttäjä/id, otsikko, kuvaus, kesto, matka ja päivämäärä), joten jokainen
parametri on tarpeellinen. Parametrien kokoaminen esimerkiksi sanakirjaksi
vain Pylintin rajan alittamiseksi tekisi koodista vaikeammin luettavaa, joten
parametrit on jätetty ennalleen.

## Korjatut ilmoitukset

Kehityksen aikana Pylintin avulla on korjattu muun muassa seuraavat asiat:

- välilyöntiongelmat (trailing whitespace)
- vaarallinen oletusarvo `params=[]` tiedostossa `db.py` (nyt `params=()`)
- virheenkäsittelijöiden käyttämätön parametri (`error` → `_error`)
