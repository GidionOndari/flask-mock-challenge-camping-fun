# Camping Fun Flask API

## Project Description
This repository contains the backend API for Access Camp's **Camping Fun** project.  
It tracks campers, activities, and signups using Flask, SQLAlchemy, and Flask-Migrate.

## Technologies / Tools Used
- Python 3.12
- Flask 3.0.3
- Flask-SQLAlchemy 3.1.1
- Flask-Migrate 4.0.7
- SQLite (development database)
- python-dotenv 1.0.1
- pytest 8.3.3

## Setup / Installation
1. Clone the repository:
   ```bash
   git clone git@github.com:GidionOndari/flask-mock-challenge-camping-fun.git
   cd flask-mock-challenge-camping-fun
   ```
2. Create a virtual environment:
   ```bash
   python3 -m venv env
   ```
3. Activate the virtual environment:
   ```bash
   # Linux/Mac
   source env/bin/activate

   # Windows
   .\env\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the API
Set the Flask app environment variable:
```bash
# Linux/Mac
export FLASK_APP=server.app:create_app

# Windows
set FLASK_APP=server.app:create_app
```
Run the development server:
```bash
flask run
```
The API will be available at: http://127.0.0.1:5000

## Models and Validations

### Camper
- `name` is required.
- `age` must be an integer between 8 and 18 (inclusive).

### Signup
- `time` must be an integer between 0 and 23 (hour of the day).

## Error Handling

### Validation Failure (HTTP 400)
```json
{
  "errors": ["validation errors"]
}
```

### Resource Not Found (HTTP 404)
Camper not found:
```json
{
  "error": "Camper not found"
}
```

Activity not found:
```json
{
  "error": "Activity not found"
}
```

## API Endpoints and Examples

### GET /campers
```json
[
  {"id": 1, "name": "Caitlin", "age": 8},
  {"id": 2, "name": "Lizzie", "age": 9}
]
```

### GET /campers/<id> (exists)
```json
{
  "id": 1,
  "name": "Nicholas Martinez",
  "age": 12,
  "signups": [
    {
      "id": 39,
      "camper_id": 1,
      "activity_id": 5,
      "time": 8,
      "activity": {"id": 5, "name": "Hiking by the stream.", "difficulty": 2}
    },
    {
      "id": 42,
      "camper_id": 1,
      "activity_id": 7,
      "time": 1,
      "activity": {"id": 7, "name": "Listening to the birds chirp.", "difficulty": 1}
    }
  ]
}
```

### GET /campers/<id> (missing)
```json
{
  "error": "Camper not found"
}
```

### POST /campers (success)
```json
{
  "id": 2,
  "name": "Zoe",
  "age": 11
}
```

### PATCH /campers/<id> (success)
```json
{
  "id": 1,
  "name": "Some name",
  "age": 10
}
```

### GET /activities
```json
[
  {"id": 1, "name": "Archery", "difficulty": 2},
  {"id": 2, "name": "Swimming", "difficulty": 3}
]
```

### DELETE /activities/<id> (missing)
```json
{
  "error": "Activity not found"
}
```

### POST /signups (success)
```json
{
  "id": 100,
  "camper_id": 1,
  "activity_id": 3,
  "time": 9,
  "activity": {"id": 3, "name": "Swim in the lake.", "difficulty": 3},
  "camper": {"id": 1, "name": "Ashley Delgado", "age": 11}
}
```

### POST /signups (validation failure)
```json
{
  "errors": ["validation errors"]
}
```

## Author
GIDION ONDARI

## License
MIT License
