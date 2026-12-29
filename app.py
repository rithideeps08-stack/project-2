from flask import Flask, render_template

app = Flask(__name__)

matches = [
    {
        "id": 1,
        "team1": "Chennai Warriors",
        "team2": "Mumbai Titans",
        "logo1": "🏏",
        "logo2": "🔥",
        "time": "7:30 PM",
        "venue": "Chennai Stadium",
        "status": "LIVE",
        "top_player": "Ram",
        "runs": 82,
        "score1": "187/5",
        "score2": "181/8",
        "wons":  5 
    },
    {
        "id": 2,
        "team1": "Delhi Kings",
        "team2": "Bangalore Stars",
        "logo1": "👑",
        "logo2": "⭐",
        "time": "6:00 PM",
        "venue": "Delhi Arena",
        "status": "UPCOMING",
        "top_player": "Arjun Kumar",
        "runs": 72,
        "score1": "190/4",
        "score2": "185/7",
        "wons": 4 
    },
    {
        "id": 3,
        "team1": "Kerala Warriors",
        "team2": "Hyderabad Lions",
        "logo1": "🟢",
        "logo2": "🦁",
        "time": "8:00 PM",
        "venue": "Kochi Stadium",
        "status": "UPCOMING",
        "top_player": "Priya Sharma",
        "runs": 65,
        "score1": "175/6",
        "score2": "170/9",
        "wons": 6 
    
    },
    {
        "id":4,
        "team1":"rajasthan royals",
        "team2":"punjab kings",
        "logo1":"👑",
        "logo2":"🔥",
        "time":"9:00 PM",
        "venue":"Jaipur Arena",
        "status":"UPCOMING",
        "top_player": "Rajesh Kumar",
        "runs": 90,
        "score1": "200/3",
        "score2": "195/6",
        "wons":  3 

    }
]


@app.route("/")
def home():
    return render_template("index.html", matches=matches)


@app.route("/result/<int:match_id>")
def result(match_id):

    match = matches[match_id - 1]

    return render_template(
        "results.html",
        match=match
    )


if __name__ == "__main__":
    app.run(debug=True)