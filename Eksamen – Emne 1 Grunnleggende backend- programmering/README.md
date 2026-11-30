# Dyrepensjonat – Flask og MySQL

**Utviklet av:** Njaal Birkeland  
**Utdanning:** Gokstad Akademiet  
**Emne:** Grunnleggende backend-programmering  
**Modul:** Python og database med Flask  
**Semester:** Høst 2026

## 1. Prosjektbeskrivelse

Prosjektet er utviklet som en del av eksamensoppgaven i Python og SQL høsten 2026.

Formålet er å utvikle et enkelt administrasjonssystem for et dyrepensjonat. Applikasjonen skal gjøre det mulig å holde oversikt over kjæledyr og deres opphold, inkludert hvilket rom kjæledyret skal benytte og hvilke datoer oppholdet gjelder.

Applikasjonen er utviklet med Python, Flask, MySQL og Jinja2.

Systemet støtter følgende funksjoner:

- Vise en oversikt over alle registrerte opphold.
- Registrere nye opphold.
- Redigere eksisterende opphold.
- Slette opphold.
- Kontrollere at rom ikke dobbeltbookes i samme tidsperiode.

## 2. Teknologier

Prosjektet benytter følgende teknologier:

| Teknologi | Bruksområde |
|---|---|
| Python | Programmeringsspråk |
| Flask | Webapplikasjon og routing |
| MySQL | Relasjonsdatabase |
| mysql-connector-python | Tilkobling mellom Python og MySQL |
| Jinja2 | Dynamisk innhold i HTML-maler |
| HTML | Struktur og skjemaer |
| CSS | Utforming og styling av nettsidene |

## 3. Filstruktur

Prosjektet er organisert med følgende filer og mapper:

```text
dyrepensjonat/
│
├── app.py
├── database.py
├── models.py
├── database.sql
├── config_local.py
│
└── templates/
    ├── index.html
    ├── about.html
    ├── stays.html
    ├── add_form.html
    └── edit_stay.html
```

**Beskrivelse av filene:**

- `app.py`: Hovedfilen som starter Flask-applikasjonen og inneholder routing og håndtering av HTTP-forespørsler.
- `database.py`: Inneholder Database-klassen med metoder for å hente, registrere, oppdatere og slette data.
- `models.py`: Inneholder Python-klassene som representerer dataobjektene.
- `database.sql`: Oppretter databasen, tabellene og legger inn eksempeldata.
- `config_local.py`: Inneholder tilkoblingsinformasjon til MySQL-databasen.
- `templates/`: Inneholder HTML-malene som brukes av Flask.

## 4. Installasjon og oppstart

### Opprett databasen

Kjør `database.sql` i MySQL.

SQL-scriptet:
- Oppretter databasen `dyrepensjonat` dersom den ikke finnes.
- Sletter eksisterende tabeller i riktig rekkefølge.
- Oppretter tabellene med primærnøkler, fremmednøkler og constraints.
- Setter inn realistiske eksempeldata.

**Merk:** Scriptet kan kjøres på nytt, men eksisterende tabeller og tilhørende data slettes før de opprettes på nytt.

### Konfigurer databasetilkoblingen

Tilkoblingsinformasjonen legges i `config_local.py` gjennom variabelen `DB_CONFIG`.

Konfigurasjonen må inneholde korrekt MySQL-vert, brukernavn, passord og databasenavn (`dyrepensjonat`).

### Start applikasjonen

Kjør følgende kommando fra oppgave 2 mappen (i Terminal vindu):

```bash
python -m flask run --debug
```

Åpne deretter applikasjonen i nettleseren:

```text
http://127.0.0.1:5000
```

## 5. Datamodell og database

Databasen heter `dyrepensjonat` og består av fire tabeller:

### Owners

Lagrer informasjon om eierne av kjæledyrene.

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| owner_id | INT | Primærnøkkel, AUTO_INCREMENT |
| name | VARCHAR(100) | Eierens navn |
| phone | VARCHAR(20) | Telefonnummer |
| email | VARCHAR(120) | E-postadresse |

### Pets

Lagrer informasjon om kjæledyrene.

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| pet_id | INT | Primærnøkkel, AUTO_INCREMENT |
| owner_id | INT | Fremmednøkkel til owners |
| name | VARCHAR(80) | Kjæledyrets navn |
| species | VARCHAR(40) | Dyreart |
| breed | VARCHAR(80) | Rase |

### Rooms

Lagrer informasjon om rommene i dyrepensjonatet.

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| room_id | INT | Primærnøkkel, AUTO_INCREMENT |
| room_number | VARCHAR(10) | Romnummer |
| room_type | VARCHAR(40) | Romtype |
| daily_rate | DECIMAL(8,2) | Døgnpris |

Romnummer er definert som UNIQUE for å sikre at hvert rom har et unikt nummer.

### Stays

Lagrer informasjon om oppholdene.

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| stay_id | INT | Primærnøkkel, AUTO_INCREMENT |
| pet_id | INT | Fremmednøkkel til pets |
| room_id | INT | Fremmednøkkel til rooms |
| check_in | DATE | Innsjekksdato |
| check_out | DATE | Utsjekksdato |

### Relasjoner

Datamodellen har følgende relasjoner:

- Én eier kan ha flere kjæledyr.
- Hvert kjæledyr tilhører én eier.
- Ett kjæledyr kan ha flere opphold.
- Hvert opphold tilhører ett kjæledyr.
- Ett rom kan benyttes av flere opphold over tid.
- Hvert opphold er knyttet til ett rom.

Alle primærnøkler er definert med AUTO_INCREMENT. Obligatoriske felter er definert med NOT NULL.

Databasen inneholder minst fem eksempelrader i hver tabell.


## 6. Flask-applikasjonen

Applikasjonen er organisert med egne Python-klasser og metoder.

### Database-klassen
Databaseoperasjonene er samlet i klassen Database i database.py.
Klassen inneholder følgende metoder:
| Metode | Funksjon |

| Metode      | Funksjon        |
|-------------|-----------------|
| get_stays() | Henter alle opphold med JOIN |
| get_pets() | Henter alle kjæledyr |
| get_rooms() | Henter alle rom |
| get_stay() | Henter ett bestemt opphold |
| add_stay() | Registrerer et nytt opphold |
| update_stay() | Oppdaterer et eksisterende opphold |
| delete_stay() | Sletter et opphold |

### Modeller

I models.py brukes egne klasser for å representere dataene:
- Stays
- Stay
- Pets
- Rooms

Databaseoperasjonene returnerer Python-objekter som Flask kan sende videre til HTML-malene.

### CRUD-funksjonalitet

Applikasjonen implementerer alle fire CRUD-operasjonene:

### Create – Registrere opphold

Brukeren velger kjæledyr og rom fra nedtrekkslister og angir innsjekks- og utsjekksdato.

### Read – Vise opphold

Alle opphold vises i en tabell. Informasjon om kjæledyr, eier og rom hentes gjennom en SQL JOIN mellom relevante tabeller.

### Update – Redigere opphold

Brukeren kan åpne et eksisterende opphold og endre kjæledyr, rom eller datoer. Skjemaet viser de eksisterende verdiene som standard.

### Delete – Slette opphold

Brukeren kan slette et opphold fra oversikten. Systemet ber om bekreftelse før slettingen gjennomføres.

### Validering og dataintegritet
- Applikasjonen inneholder kontroller for:
- Obligatoriske felt.
- Gyldig datoformat.
- Utsjekksdato må være etter innsjekksdato.
- Kjæledyr og rom må finnes i databasen.
- Rom kan ikke være opptatt av to kjæledyr samtidig.

Alle SQL-spørringer som mottar parametere bruker parameteriserte spørringer med %s som plassholdere.

## 7. Testtilfeller

Applikasjonen er testet manuelt gjennom nettleseren og MySQL.

|Nr. | Test | Forventet resultat | Faktisk resultat |
|-------------|---|---|---|
| 1 | Vise alle opphold | Alle opphold vises med kjæledyr, eier og rom | Bestått |
| 2 | Registrere nytt opphold | Oppholdet lagres og vises i oversikten | Bestått |
| 3 | Registrere overlappende opphold i samme rom | Registreringen avvises | Bestått |
| 4 | Utsjekksdato før innsjekksdato | Brukeren får feilmelding | Bestått |
| 5 | Ikke velge kjæledyr eller rom | Nettleseren hindrer innsending | Bestått |
| 6 | Redigere eksisterende opphold | Endringene lagres i databasen | Bestått |
| 7 | Slette eksisterende opphold | Oppholdet fjernes fra databasen | Bestått |

Testene bekrefter at applikasjonens hovedfunksjonalitet fungerer som forventet.

## 8. Kjente begrensninger og mulige forbedringer

Applikasjonen er utviklet som en eksamensoppgave og er ikke ment som et ferdig produksjonssystem.

Mulige forbedringer ved videreutvikling:

- Innlogging og brukeradministrasjon.
- Bedre sikkerhet og tilgangskontroll.
- CSRF-beskyttelse på skjemaene.
- Mer omfattende automatisk testing.
- Bedre håndtering av samtidige reservasjoner.
- Mulighet for å administrere eiere, kjæledyr og rom direkte i applikasjonen.

Ved samtidige registreringer kan den separate kontrollen av romtilgjengelighet og 
etterfølgende INSERT i teorien gi en kappløpssituasjon. 
En produksjonsløsning bør derfor ha sterkere transaksjons- og låsemekanismer.

Det er ikke avdekket funksjonsfeil i de gjennomførte manuelle testene.

## 9. KI-bruk

KI er benyttet som støtte under utviklingen av prosjektet.

En nærmere beskrivelse av hvordan KI er brukt, hvilke bidrag den har gitt, 
og hvordan forslagene er vurdert og videreutviklet, fremgår av den separate filen KI-dokumentasjon.md.
