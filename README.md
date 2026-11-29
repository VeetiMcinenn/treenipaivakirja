# Treenipäiväkirja

Sovellus on treenipäiväkirja, johon käyttäjät voivat kirjata harjoituksiaan ja
seurata sekä omia että muiden käyttäjien harjoituksia.

## Toiminnot

- Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
- Käyttäjä pystyy lisäämään sovellukseen harjoituksia. Lisäksi käyttäjä pystyy muokkaamaan ja poistamaan lisäämiään harjoituksia.
- Käyttäjä näkee sovellukseen lisätyt harjoitukset. Käyttäjä näkee sekä itse lisäämänsä että muiden käyttäjien lisäämät harjoitukset.
- Käyttäjä pystyy etsimään harjoituksia hakusanalla tai muulla perusteella (harjoituksen tyyppi/laji yms). Käyttäjä pystyy hakemaan sekä itse lisäämiään että muiden käyttäjien lisäämiä harjoituksia.
- Sovelluksessa on käyttäjäsivut, jotka näyttävät jokaisesta käyttäjästä tilastoja, kuten tehtyjen harjoitusten määrä ja lempilajit ja käyttäjän lisäämät harjoitukset.
- Tietokohteille on valittavissa useampia luokitteluja (harjoituksen laji, intensiteetti). Valittavissa olevat luokittelut tulee määritellä tietokannassa. Käyttäjä voi valita jokaisen luokittelun kohdalla yhden tai useamman vaihtoehdon.
- Sovelluksessa on pääasiallisen tietokohteen lisäksi toissijainen tietokohde, joka täydentää pääasiallista tietokohdetta. Käyttäjä pystyy lisäämään kommentteja omiin ja muiden harjoituksiin, sekä käyttäjä pystyy tykkäämään muiden harjoituksista.

## Nykyinen tilanne

Tällä hetkellä sovelluksessa toimivat:

- tunnuksen luominen, sisäänkirjautuminen ja uloskirjautuminen
- harjoituksen lisääminen, muokkaaminen ja poistaminen (vain omat harjoitukset)
- kaikkien harjoitusten listaus etusivulla ja yksittäisen harjoituksen sivu
- harjoitusten haku hakusanalla otsikosta ja kuvauksesta
- käyttäjäsivut, jotka näyttävät käyttäjän tilastot (harjoitusten määrä, harjoitusaika ja matka yhteensä, ensimmäisen ja viimeisimmän harjoituksen päivämäärä, saadut tykkäykset sekä lempilajit) ja käyttäjän lisäämät harjoitukset
- harjoituksen luokittelu: harjoitukselle voi valita lajin (esim. juoksu, kuntosali) ja intensiteetin (kevyt, kohtalainen, raskas). Kustakin luokittelusta voi valita yhden tai useamman vaihtoehdon. Vaihtoehdot on määritelty tietokannassa (tiedosto `init.sql`).
- kommenttien kirjoittaminen omiin ja muiden käyttäjien harjoituksiin
- tykkääminen muiden käyttäjien harjoituksista (tykkäyksen voi myös perua)
- lomakkeiden tietojen tarkastus: virheellisistä tiedoista näytetään virheilmoitus lomakkeen yhteydessä, ja jo syötetyt tiedot säilyvät lomakkeella. Harjoituksen päivämäärä ei voi olla tulevaisuudessa.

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

Käynnistä sovellus komennolla:

```
$ flask run
```

Sovellus on tämän jälkeen käytettävissä osoitteessa `http://127.0.0.1:5000`.

## Testaaminen

1. Luo tunnus sivulla *Luo tunnus*. Tunnuksessa tulee olla 3–16 merkkiä (kirjaimia, numeroita, _ tai -) ja salasanassa 8–100 merkkiä. Kirjaudu sisään tunnuksen luomisen jälkeen näkyvällä *Kirjaudu sisään* -painikkeella.
2. Lisää harjoitus linkistä *Lisää harjoitus*. Valitse harjoitukselle laji ja intensiteetti. Kustakin luokittelusta voi valita useamman vaihtoehdon.
3. Avaa harjoitus etusivun listasta. Harjoituksen sivulla näkyvät harjoituksen tiedot, luokittelut ja kommentit. Omaa harjoitusta voi muokata (myös luokitteluja), ja sen voi poistaa.
4. Kokeile hakua linkistä *Hae harjoituksia*. Haku etsii hakusanaa harjoituksen otsikosta ja kuvauksesta.
5. Avaa oma käyttäjäsivusi painamalla etusivulla omaa käyttäjänimeäsi. Sivulla näkyvät tilastosi ja lisäämäsi harjoitukset. Myös muiden käyttäjien nimet ovat linkkejä heidän käyttäjäsivuilleen.
6. Luo toinen tunnus ja tarkista, että toisen käyttäjän harjoitukset näkyvät mutta niitä ei voi muokata.
7. Kirjoita toisella tunnuksella kommentti ensimmäisen käyttäjän harjoitukseen ja tykkää harjoituksesta. Kommentti ja tykkäys näkyvät harjoituksen sivulla kaikille, ja tykkäys näkyy myös ensimmäisen käyttäjän käyttäjäsivulla. Omasta harjoituksesta ei voi tykätä.
8. Kokeile lähettää lomakkeita virheellisillä tiedoilla, esimerkiksi liian lyhyellä salasanalla tai harjoituksella, jonka kesto on 0 minuuttia. Sovellus näyttää virheilmoituksen eikä tallenna tietoja.
