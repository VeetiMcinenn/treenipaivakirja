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

## Pylint

Pylintin raportti sovelluksen lopullisesta versiosta ja perustelut
korjaamatta jätetyille ilmoituksille ovat tiedostossa
[pylint-report.md](pylint-report.md).
