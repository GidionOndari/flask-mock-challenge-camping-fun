# Camping Fun Flask API

This repository contains the backend API for Access Camp's Camping Fun project. 
It tracks campers, activities, and signups using Flask, SQLAlchemy, and Flask-Migrate.
## Setup

1. Clone the repository
2. Create virtual environment: `python3 -m venv env`
3. Activate: `source env/bin/activate` (Linux/Mac) or `.\\env\\Scripts\\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
## Running the API

Run `flask run` after setting `FLASK_APP=server.app:create_app`.  
The API runs at http://127.0.0.1:5000
## Endpoints

- GET /campers
- GET /campers/<id>
- POST /campers
- PATCH /campers/<id>
- GET /activities
- DELETE /activities/<id>
- POST /signups
### Example: GET /campers
```json
[
  {"id": 1, "name": "Caitlin", "age": 8},
  {"id": 2, "name": "Lizzie", "age": 9}
]
