from flask import Flask,render_template,request,redirect,url_for,jsonify
from flask_cors import CORS
import pymongo
import os

app = Flask(__name__)


CORS(app,resources={
        r"/*": {
            "origins": [
                "http://localhost:3000",
                "http://127.0.0.1:3000"
            ]
        }
    }, supports_credentials=False )

mongo_uri = os.getenv("MONGO_URI")

print("mongouri",mongo_uri)
if not mongo_uri:
    raise RuntimeError("MONGO URI environment variable is not set")

client  = pymongo.MongoClient(mongo_uri)

db = client.test
collection = db["flask-users"]

try:
    client.admin.command('ping')
    print("Mongo Atlas connected Successfully")
except Exception as e:
    print("Mongo Db Connection Failed",e)
@app.route('/submit',methods=['POST'])
def submit():
    try:
        data = request.get_json()

        name = data.get('name').strip()
        email = data.get('email').strip()

        print('Line 28 Name:', name)
        print('Line 29 Email:', email)
        form_data = dict(data)
        print("Line 31 Form data",form_data)
        collection.insert_one(form_data)
        return jsonify({
            'message': "Form Submitted Successfully"
            }),200
    except Exception as e:
        print("Error: ",e)

        return jsonify({
            "success": False,
            "error": str(e)
            }),500
   
if __name__ == "__main__":
    app.run(host="0.0.0.0", port="5000",debug=True)

