import csv
import json
from flask import Flask, request

app = Flask(__name__)

# Load all movie data
movies = []
with open("imdb-movie-data.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        movies.append(row)

def filter_movies_by_genre(genre):
    filtered = []
    for movie in movies:
        # split on commas, strip whitespace
        genre_list = [g.strip() for g in movie["Genre"].split(",")]
        if any(genre.lower() == g.lower() for g in genre_list):
            filtered.append(movie)
    return filtered

@app.route("/", methods=["GET"])
def home():
    genre = request.args.get("genre")
    if genre:
        filtered = filter_movies_by_genre(genre)
        # return JSON *as text* so HTTParty won’t auto-parse it
        return json.dumps(filtered), 200, {"Content-Type": "text/plain"}
    else:
        error = {"error": "Please provide a genre parameter in the query string."}
        return json.dumps(error), 400, {"Content-Type": "text/plain"}

@app.route("/<genre>", methods=["GET"])
def get_movies_by_genre(genre):
    filtered = filter_movies_by_genre(genre)
    return json.dumps(filtered), 200, {"Content-Type": "text/plain"}

@app.route("/hello", methods=["GET"])
def hello():
    return "Hello, world!"

if __name__ == "__main__":
    import os
    if os.environ.get("RUN_SERVER", "false").lower() == "true":
        app.run(host="0.0.0.0", port=8080, debug=True)
