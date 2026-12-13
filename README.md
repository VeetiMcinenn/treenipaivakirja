# Treenipäiväkirja

Sovellus on treenipäiväkirja, johon käyttäjät voivat kirjata harjoituksiaan ja
seurata sekä omia että muiden käyttäjien harjoituksia.

## Toiminnot

- Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
- Käyttäjä pystyy lisäämään sovellukseen harjoituksia. Lisäksi käyttäjä pystyy muokkaamaan ja poistamaan lisäämiään harjoituksia.
- Käyttäjä näkee sovellukseen lisätyt harjoitukset. Käyttäjä näkee sekä itse lisäämänsä että muiden käyttäjien lisäämät harjoitukset.
- Käyttäjä pystyy etsimään harjoituksia hakusanalla. Haku kohdistuu sekä omiin että muiden käyttäjien harjoituksiin.
- Sovelluksessa on käyttäjäsivut, jotka näyttävät jokaisesta käyttäjästä tilastoja (esim. harjoitusten määrä, harjoitusaika, matka, saadut tykkäykset ja lempilajit) sekä käyttäjän lisäämät harjoitukset.
- Harjoitukselle voi valita luokitteluja: lajeja voi valita yhden tai useamman, intensiteetin vain yhden (kevyt, kohtalainen, raskas tai vaihteleva). Vaihtoehdot on määritelty tietokannassa (tiedosto `init.sql`).
- Toissijaisina tietokohteina käyttäjä pystyy kommentoimaan omia ja muiden harjoituksia sekä tykkäämään muiden harjoituksista.

## Käytettävyys ja ulkoasu

- Jokaisella sivulla on navigointipalkki (etusivu, haku, harjoituksen lisäys, oma sivu, kirjautuminen).
- Ulkoasu on toteutettu itse kirjoitetulla CSS:llä (`static/main.css`).
- Etusivun harjoituslista on sivutettu (10 harjoitusta sivulla).
- Lomakkeiden virheistä näytetään virheilmoitus lomakkeen yhteydessä, ja jo syötetyt tiedot säilyvät. Onnistuneesta lisäyksestä, muokkauksesta ja poistosta näytetään ilmoitus.
- Virheelliset osoitteet ja kielletyt toiminnot näyttävät oman virhesivun (404 ja 403).
- Kirjautumisen jälkeen käyttäjä palaa sivulle, jolta hän siirtyi kirjautumaan.
- Kuvauksen ja kommenttien rivinvaihdot näkyvät sivulla.

## Sovelluksen käynnistäminen

Asenna `flask`-kirjasto virtuaaliympäristöön:

```
$ python3 -m venv venv
$ source venv/bin/activate
$ pip install flask
```

Windowsissa virtuaaliympäristö aktivoidaan komennolla `venv\Scripts\activate`.

Luo sovelluksen tietokanta tiedoston `schema.sql` perusteella ja lisää
luokitteluiden vaihtoehdot tiedostosta `init.sql`:

```
$ sqlite3 database.db < schema.sql
$ sqlite3 database.db < init.sql
```

Jos `sqlite3`-komento ei ole käytettävissä, tietokannan voi luoda myös Pythonilla:

```
$ python3 -c "import sqlite3; sqlite3.connect('database.db').executescript(open('schema.sql').read())"
$ python3 -c "import sqlite3; sqlite3.connect('database.db').executescript(open('init.sql', encoding='utf-8').read())"
```

Jos sinulla on jo sovelluksen aiemman version tietokanta, poista tiedosto
`database.db` ja luo tietokanta uudestaan, koska tietokannan rakenne on muuttunut.

Sovelluksen salainen avain luetaan ympäristömuuttujasta `TREENI_SECRET_KEY`.
Jos muuttujaa ei ole asetettu, sovellus luo käynnistyessään satunnaisen
avaimen, jolloin kirjautumiset päättyvät sovelluksen uudelleenkäynnistyksessä.

```
$ export TREENI_SECRET_KEY=jokin-pitka-satunnainen-merkkijono
```

Käynnistä sovellus komennolla:

```
$ flask run
```

Sovellus on tämän jälkeen käytettävissä osoitteessa `http://127.0.0.1:5000`.

## Testaaminen

1. Luo tunnus navigointipalkin linkistä *Luo tunnus*. Tunnuksessa tulee olla 3–16 merkkiä (kirjaimia, numeroita, _ tai -) ja salasanassa 8–100 merkkiä. Kirjaudu sisään tunnuksen luomisen jälkeen näkyvällä *Kirjaudu sisään* -painikkeella.
2. Lisää harjoitus linkistä *Lisää harjoitus*. Valitse harjoitukselle yksi tai useampi laji ja yksi intensiteetti.
3. Harjoituksen sivulla näkyvät harjoituksen tiedot, luokittelut, tykkäykset ja kommentit. Omaa harjoitusta voi muokata (myös luokitteluja), ja sen voi poistaa.
4. Kokeile hakua linkistä *Haku*. Haku etsii hakusanaa harjoituksen otsikosta ja kuvauksesta.
5. Avaa oma käyttäjäsivusi linkistä *Oma sivu*. Sivulla näkyvät tilastosi ja lisäämäsi harjoitukset. Myös muiden käyttäjien nimet ovat linkkejä heidän käyttäjäsivuilleen.
6. Luo toinen tunnus ja tarkista, että toisen käyttäjän harjoitukset näkyvät mutta niitä ei voi muokata.
7. Kirjoita toisella tunnuksella kommentti ensimmäisen käyttäjän harjoitukseen ja tykkää harjoituksesta. Kommentti ja tykkäys näkyvät harjoituksen sivulla kaikille, ja tykkäys näkyy myös ensimmäisen käyttäjän käyttäjäsivulla. Omasta harjoituksesta ei voi tykätä.
8. Kokeile lähettää lomakkeita virheellisillä tiedoilla, esimerkiksi liian lyhyellä salasanalla tai harjoituksella, jonka kesto on 0 minuuttia. Sovellus näyttää virheilmoituksen eikä tallenna tietoja.
9. Kokeile avata olematon harjoitus (esim. `/workout/99999`) tai toisen käyttäjän harjoituksen muokkaussivu. Sovellus näyttää virhesivun.

## Sovelluksen testaus suurella tietomäärällä

Sovelluksen toimintaa testattiin suurella tietomäärällä tiedoston
[seed.py](seed.py) avulla. Skripti tyhjentää tietokannan ja luo siihen
testiaineiston, jossa on

- 1 000 käyttäjää (tunnukset `user1`–`user1000`, salasana `salasana`)
- 1 000 000 harjoitusta, joista jokaisella on satunnainen laji ja intensiteetti
- 1 000 000 kommenttia
- noin 1 000 000 tykkäystä

Testidatan voi luoda seuraavasti (luo ensin tyhjä tietokanta yllä olevien
ohjeiden mukaisesti):

```
$ python3 seed.py
```

Tietokannan koko oli testidatan kanssa noin 200 Mt. Mittaukset tehtiin
Windows-kannettavalla (Python 3.13, Flask 3.1). Sivupyyntöjen kesto mitattiin
kurssimateriaalin tapaan `before_request`- ja `after_request`-funktioilla, jotka
on poistettu koodista mittausten jälkeen.

### Mittaukset ilman indeksejä

| Sivu | Kesto |
| --- | --- |
| Etusivu, sivu 1 (`/1`) | 0,41 s |
| Etusivu, sivu 2 (`/2`) | 0,39 s |
| Etusivu, sivu 50 000 (`/50000`) | 10,55 s |
| Harjoituksen sivu (`/workout/123456`) | 0,11 s |
| Käyttäjäsivu (`/user/42`) | 0,73 s |
| Haku (`/search?query=workout12345`) | 0,19 s |

Etusivun kysely joutui järjestämään kaikki miljoona harjoitusta päivämäärän
mukaan jokaisella sivunlatauksella, ja käyttäjäsivun kyselyt kävivät läpi koko
`workouts`-taulun. Harjoituksen sivulla kommenttien haku kävi läpi koko
`comments`-taulun.

### Indeksien lisääminen

Tietokantaan (`schema.sql`) lisättiin seuraavat indeksit:

```sql
CREATE INDEX idx_workouts_sent_at ON workouts (sent_at);
CREATE INDEX idx_workouts_user ON workouts (user_id, sent_at);
CREATE INDEX idx_comments_workout ON comments (workout_id);
```

Tykkäyksille ja harjoitusten luokitteluille ei tarvittu erillistä indeksiä,
koska niiden `UNIQUE(workout_id, ...)`-ehto luo valmiiksi indeksin, joka alkaa
sarakkeella `workout_id`.

### Mittaukset indeksien kanssa

| Sivu | Ilman indeksejä | Indeksien kanssa |
| --- | --- | --- |
| Etusivu, sivu 1 (`/1`) | 0,41 s | 0,03 s |
| Etusivu, sivu 2 (`/2`) | 0,39 s | 0,02 s |
| Etusivu, sivu 50 000 (`/50000`) | 10,55 s | 2,46 s |
| Harjoituksen sivu (`/workout/123456`) | 0,11 s | 0,01 s |
| Käyttäjäsivu (`/user/42`) | 0,73 s | 0,05 s |
| Haku (`/search?query=workout12345`) | 0,19 s | 0,19 s |

Indeksit nopeuttivat etusivua, harjoituksen sivua ja käyttäjäsivua noin
10–15-kertaisesti. Etusivun hyvin kaukaiset sivut ovat edelleen hitaampia,
koska `OFFSET` joutuu käymään läpi kaikki edeltävät rivit, mutta käytännössä
käyttäjät selaavat lähinnä ensimmäisiä sivuja.

Indeksin lisäämisen jälkeen haku hidastui aluksi 0,19 sekunnista 5,04
sekuntiin. Syynä oli, että SQLite alkoi käydä harjoitukset läpi
päivämääräindeksin järjestyksessä välttääkseen järjestämisen, mikä on
hakuehdon `LIKE '%...%'` kanssa hitaampaa kuin taulun läpikäynti
järjestyksessä. Hakukyselyyn lisättiin siksi määre `NOT INDEXED`, jolloin haku
on yhtä nopea kuin ilman indeksejä.

## Pylint

Pylintin raportti sovelluksen lopullisesta versiosta ja perustelut
korjaamatta jätetyille ilmoituksille ovat tiedostossa
[pylint-report.md](pylint-report.md).
