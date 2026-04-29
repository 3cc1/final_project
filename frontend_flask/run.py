from flask import Flask, render_template, request, redirect
import requests

app = Flask(
    __name__,
    template_folder="../webpage",
    static_folder="../webpage"
)

API_URL = "http://127.0.0.1:8000/api"


@app.route("/")
def home():
    response = requests.get("http://127.0.0.1:8000/api/events")
    events = response.json()
    return render_template("index.html", events=events)


@app.route("/events")
def events_page():
    response = requests.get("http://127.0.0.1:8000/api/events")
    events = response.json()

    return render_template("events.html", events=events)


@app.route("/details/<int:event_id>")
def details(event_id):
    response = requests.get(
        f"http://127.0.0.1:8000/api/events/{event_id}"
    )

    event = response.json()

    return render_template(
        "details.html",
        event=event
    )


@app.route("/admin", methods=["GET", "POST"])
def admin():

    if request.method == "POST":

        response = requests.get("http://127.0.0.1:8000/api/events")
        current_events = response.json()

        next_id = len(current_events) + 1

        new_event = {
            "id": next_id,
            "title": request.form["title"],
            "description": request.form["description"],
            "category": request.form["category"],
            "location": request.form["location"],
            "startTime": request.form["startTime"],
            "endTime": request.form["endTime"],
            "organizer": request.form["organizer"],
            "tags": []
        }

        requests.post(
            "http://127.0.0.1:8000/api/events",
            json=new_event
        )

        return redirect("/admin")

    response = requests.get(
        "http://127.0.0.1:8000/api/events"
    )

    events = response.json()

    return render_template(
        "admin.html",
        events=events
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)