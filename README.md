# Inventory Management API

## Features
- CRUD operations
- External API integration (OpenFoodFacts)
- CLI interface
- Unit testing

## Setup
pip install -r requirements.txt

## Run App
python app.py

## Run CLI
python cli.py

## Run Tests
python -m unittest discover tests

## Endpoints

GET /items/
POST /items/
GET /items/<id>
PATCH /items/<id>
DELETE /items/<id>
GET /items/fetch/<barcode>
POST /items/fetch/<barcode>/save