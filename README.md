# Treenipäiväkirja

Sovellus on treenipäiväkirja, johon käyttäjät voivat kirjata harjoituksiaan ja
seurata sekä omia että muiden käyttäjien harjoituksia.

## Toiminnot

- Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
- Käyttäjä pystyy lisäämään sovellukseen harjoituksia. Lisäksi käyttäjä pystyy muokkaamaan ja poistamaan lisäämiään harjoituksia.
- Käyttäjä näkee sovellukseen lisätyt harjoitukset. Käyttäjä näkee sekä itse lisäämänsä että muiden käyttäjien lisäämät harjoitukset.
- Käyttäjä pystyy etsimään harjoituksia hakusanalla tai muulla perusteella (harjoituksen tyyppi/laji yms). Käyttäjä pystyy hakemaan sekä itse lisäämiään että muiden käyttäjien lisäämiä harjoituksia.
- Sovelluksessa on käyttäjäsivut, jotka näyttävät jokaisesta käyttäjästä tilastoja, kuten tehtyjen harjoitusten määrä ja lempilajit ja käyttäjän lisäämät harjoitukset.
- Tietokohteille on valittavissa useampia luokitteluja (harjoituksen tyyppi, intensiteetti). Valittavissa olevat luokittelut tulee määritellä tietokannassa. Käyttäjä voi valita jokaisen luokittelun kohdalla yhden tai useamman vaihtoehdon.
- Sovelluksessa on pääasiallisen tietokohteen lisäksi toissijainen tietokohde, joka täydentää pääasiallista tietokohdetta. Käyttäjä pystyy lisäämään kommentteja omaan ja muiden harjoitukiin, sekä käyttäjä pystyy tykkäämään muiden harjoituksista.

## Nykyinen tilanne

Tällä hetkellä sovelluksessa toimivat:

- tunnuksen luominen, sisäänkirjautuminen ja uloskirjautuminen
- harjoituksen lisääminen, muokkaaminen ja poistaminen (vain omat harjoitukset)
- kaikkien harjoitusten listaus etusivulla ja yksittäisen harjoituksen sivu
- harjoitusten haku hakusanalla otsikosta ja kuvauksesta

## Sovelluksen käynnistäminen

Asenna `flask`-kirjasto virtuaaliympäristöön:

```
$ python3 -m venv venv
$ source venv/bin/activate
$ pip install flask
```

Windowsissa virtuaaliympäristö aktivoidaan komennolla `venv\Scripts\activate`.

Luo sovelluksen tietokanta tiedoston `schema.sql` perusteella:

```
$ sqlite3 database.db < schema.sql
```

Jos `sqlite3`-komento ei ole käytettävissä, tietokannan voi luoda myös Pythonilla:

```
$ python3 -c "import sqlite3; sqlite3.connect('database.db').executescript(open('schema.sql').read())"
```

Käynnistä sovellus komennolla:

```
$ flask run
```

Sovellus on tämän jälkeen käytettävissä osoitteessa `http://127.0.0.1:5000`.

## Testaaminen

1. Luo tunnus sivulla *Luo tunnus* ja kirjaudu sisään.
2. Lisää harjoitus linkistä *Lisää harjoitus*.
3. Avaa harjoitus etusivun listasta. Omaa harjoitusta voi muokata ja sen voi poistaa.
4. Kokeile hakua linkistä *Hae harjoituksia*. Haku etsii hakusanaa harjoituksen otsikosta ja kuvauksesta.
5. Luo toinen tunnus ja tarkista, että toisen käyttäjän harjoitukset näkyvät mutta niitä ei voi muokata.
