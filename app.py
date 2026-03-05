import os
import json
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
import pymongo

load_dotenv()
MongoURI =os.getenv("MONGO_URI")
client = pymongo.MongoClient(MongoURI)

db = client.test

collection = db['tutedude']
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/testApi')
def readData():
    json_file = os.path.join(os.path.dirname(__file__), 'Data.json')
    with open(json_file, 'r') as f:
        data = json.load(f)
    return jsonify(data['users']) 

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/submit', methods=['POST'])
def submit(): 
    form_data = request.form.to_dict()
    print(f"Received data: {form_data}")
    try:
        result = collection.insert_one(form_data)
        print(f"Data inserted with ID: {result.inserted_id}")
        return 'Data submitted successfully!'
    except Exception as e:
        print(f"Error inserting data: {e}")
        return f'Error submitting form: {str(e)}', 500

if __name__ == '__main__':
    app.run(debug=True)
