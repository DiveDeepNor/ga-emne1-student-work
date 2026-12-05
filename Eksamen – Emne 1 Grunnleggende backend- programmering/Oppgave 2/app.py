from flask import Flask, render_template, request, redirect
from datetime import date
from mysql.connector import Error
from database import Database

app = Flask(__name__)
app.url_map.strict_slashes = False

db = Database()


# Route til Index / Hovedside
@app.route("/")
def index():
    return render_template(
        "index.html",
        heading = "Eksamensoppgave Goxstad Akademiet"
    )


# Route til About/ Om
@app.route("/about")
def about():
    return render_template(
        "about.html",
        author = "Njaal Birkeland!"
    )


# Route til Stays / Vis opphold
@app.route("/stays")
def stays():
    try:
        rows = db.get_stays()

    except Error:
        app.logger.exception("Database query failed")
        return "Database unavailable", 503

    return render_template("stays.html", rows=rows)


# Route for å legge til et nytt opphold
@app.route("/add", methods=["GET", "POST"])
def add_stay():
    # Bruker GET for å åpne input side
    if request.method == "GET":
        return render_template(
            "add_form.html", pets=db.get_pets(), rooms=db.get_rooms())

    # Bruk POST til å hente data fra HTML-skjemaet på input side
    form = request.form

    pet_id = form.get("pet_id", "")
    room_id = form.get("room_id", "")
    check_in = form.get("check_in", "")
    check_out = form.get("check_out", "")

    if not all([pet_id, room_id, check_in, check_out]):
        return render_template(
            "add_form.html",
            pets=db.get_pets(),
            rooms=db.get_rooms(),
            error="Alle feltene må fylles ut."
        ), 400

    try:
        check_in_date = date.fromisoformat(check_in)
        check_out_date = date.fromisoformat(check_out)

    except ValueError:
        return render_template(
            "add_form.html",
            pets=db.get_pets(),
            rooms=db.get_rooms(),
            error="Ugyldig dato."
        ), 400

    if check_out_date <= check_in_date:
        return render_template(
            "add_form.html",
            pets=db.get_pets(),
            rooms=db.get_rooms(),
            error="Utsjekksdato må være etter innsjekksdato."
        ), 400

    try:
        pet_id = int(pet_id)
        room_id = int(room_id)


    except ValueError:
        return render_template(
            "add_form.html",
            pets=db.get_pets(),
            rooms=db.get_rooms(),
            error="Ugyldig ID. Velg et kjæledyr og et rom fra listene."
        ), 400

    # Kontrollerer at kjæledyr og rom finnes, samt at rom er ledig
    pets = db.get_pets()
    rooms = db.get_rooms()

    valid_pet_ids = {pet.pet_id for pet in pets}
    valid_room_ids = {room.room_id for room in rooms}

    if pet_id not in valid_pet_ids or room_id not in valid_room_ids:
        return render_template(
            "add_form.html",
            pets=pets,
            rooms=rooms,
            error="Ugyldig valg av kjæledyr eller rom."
        ), 400

    try:
        result = db.add_stay(
            pet_id, room_id, check_in_date, check_out_date
        )

    except Error:
        app.logger.exception("Failed to register stay")
        return render_template(
            "add_form.html",
            pets=db.get_pets(),
            rooms=db.get_rooms(),
            error="Kunne ikke registrere oppholdet."
        ), 503

    if result:
        return redirect("/stays", code=303)

    return render_template(
        "add_form.html",
        pets=db.get_pets(),
        rooms=db.get_rooms(),
        error="Rommet er allerede opptatt i valgt periode."
    ), 409


# Route for å editere et eksisterende opphold.
@app.route("/edit/<int:stay_id>", methods=["GET", "POST"])
def edit_stay(stay_id):

    stay = db.get_stay(stay_id)

    if stay is None:
        return "Oppholdet ble ikke funnet.", 404

    pets = db.get_pets()
    rooms = db.get_rooms()

    # Bruker GET for å vise eksisterende opphold
    if request.method == "GET":
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms
        )

    # Bruker POST for å hente data fra redigeringsskjemaet
    form = request.form

    pet_id = form.get("pet_id", "")
    room_id = form.get("room_id", "")
    check_in = form.get("check_in", "")
    check_out = form.get("check_out", "")

    # Kontrollere at alle feltene er fylt ut
    if not all([pet_id, room_id, check_in, check_out]):
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Alle feltene må fylles ut."
        ), 400

    # Kontrollerer datoformat
    try:
        check_in_date = date.fromisoformat(check_in)
        check_out_date = date.fromisoformat(check_out)

    except ValueError:
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Ugyldig dato."
        ), 400

    # Kontrollerer at utsjekk er etter insjekk
    if check_out_date <= check_in_date:
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Utsjekksdato må være etter innsjekksdato."
        ), 400

    # Konverterer ID for pet og room til heltall
    try:
        pet_id = int(pet_id)
        room_id = int(room_id)

    except ValueError:
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Ugyldig ID."
        ), 400

    # Kontrollerer at kjæledyr og rom finnes
    valid_pet_ids = {pet.pet_id for pet in pets}
    valid_room_ids = {room.room_id for room in rooms}

    if pet_id not in valid_pet_ids or room_id not in valid_room_ids:
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Ugyldig valg av kjæledyr eller rom."
        ), 400

    # Oppdaterer oppholdet i databasen
    try:
        result = db.update_stay(
            stay_id, pet_id, room_id, check_in_date, check_out_date
        )

    except Error:
        app.logger.exception("Failed to update stay")
        return render_template(
            "edit_stay.html",
            stay=stay,
            pets=pets,
            rooms=rooms,
            error="Kunne ikke oppdatere oppholdet."
        ), 503

    # Sjekker resultatet
    if result:
        return redirect("/stays", code=303)

    return render_template(
        "edit_stay.html",
        stay=stay,
        pets=pets,
        rooms=rooms,
        error="Rommet er allerede opptatt i valgt periode."
    ), 409


# Route for å slette et opphold
@app.route("/delete/<int:stay_id>", methods=["POST"])
def delete_stay(stay_id):
    try:
        deleted = db.delete_stay(stay_id)

    except Error:
        app.logger.exception("Delete query failed")
        return "Database unavailable", 503

    if not deleted:
        return "Oppholdet ble ikke funnet.", 404

    return redirect("/stays", code=303)

