# Welcome to My Imdb Api
***

## Task
The challenge is to provide 
n easy-to-use HTTP API that allows users to query and retrieve movie data by genre from a large CSV dataset.

## Description
This Flask-based application loads movie records from a CSV file and exposes endpoints that filter movies based on a given genre. 
It parses the Genre field into individual genres, performs case-insensitive matching, and returns the results as JSON.

## Installation
n/a

## Usage
python app.py
# By query string
curl "http://localhost:8080/?genre=Comedy"

# By URL path
curl "http://localhost:8080/Comedy"

### The Core Team
Emmanuel Awe


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
