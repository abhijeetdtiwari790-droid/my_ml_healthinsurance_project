from flask import Flask,request,jsonify
from flask_cors import CORS
import sqlite3
import pandas as pd
from datetime import datetime
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_squared_error
import os
import joblib
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier, XGBRegressor
app = Flask(__name__)
CORS(app) # ADDED - for frontend connection
db_name = "health_insurance.db"

def create_db():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("""
        create table if not exists admin_detail(
            admin_id integer primary key autoincrement,
            email_id varchar(30),
            pwd varchar(10)
        )""")
    cursor.execute("""
        create table if not exists users_detail(
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name varchar(20),
            address varchar(100),
            city varchar(20),
            mobile_no varchar(10),
            email_id varchar(50),
            pwd varchar(10) NOT NULL
        )""")
    # ADDED - Table to save user inputs for table view
    cursor.execute("""
        create table if not exists user_predictions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Age INTEGER,
            Gender TEXT,
            Marital_Status TEXT,
            Occupation TEXT,
            Annual_Income INTEGER,
            BMI REAL,
            Smoking_Status TEXT,
            Alcohol_Consumption TEXT,
            Exercise_Frequency TEXT,
            Diabetes TEXT,
            Hypertension TEXT,
            Heart_Disease TEXT,
            Family_History TEXT,
            Number_of_Dependents INTEGER,
            City_Type TEXT,
            Existing_Insurance TEXT,
            Claim_History INTEGER,
            Preferred_Coverage TEXT,
            Premium_Budget INTEGER,
            Coverage_Amount INTEGER,
            Insurance_Company TEXT,
            Predicted_Plan TEXT,
            Created_At TEXT
        )""")
    conn.commit()
    conn.close()
create_db()
@app.route("/")
def home():
    print("hello")
    return jsonify({"message":"Backend Running"})

@app.route("/api/register",methods=["POST"])
def register():
    data = request.json
    name = data['name']
    address = data['address']
    city = data['city']
    mno = data['mno']
    email = data['email']
    pwd = data['pwd']
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute("""
            insert into users_detail(user_name,address,city,mobile_no,email_id,pwd)
             values (?,?,?,?,?,?)
        """,(name,address,city,mno,email,pwd))
        conn.commit()
        conn.close()
        return jsonify({'status':'success','message':'Register SuccessFully'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'status':'error','message':'Error In Registration'}), 400

@app.route("/api/login",methods=["POST"])
def login():
    data = request.json
    email = data['email']
    pwd = data['pwd']
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute("""
            select * from admin_detail where email_id=? and pwd=?
        """,(email,pwd))
        row = cursor.fetchone()
        conn.close()
        if row:
            return jsonify({'status':'success','message':'Admin Login SuccessFully'}), 201
        else:
            conn = sqlite3.connect(db_name)
            cursor = conn.cursor()
            cursor.execute("""
                select * from users_detail where email_id=? and pwd=?
            """,(email,pwd))
            row2 = cursor.fetchone()
            conn.close()
            if row2:
                return jsonify({'status':'success','message':'User Login SuccessFully'}), 201
            else:
                return jsonify({'status':'Error','message':'Check Your Email Id or Password'}), 401
    except sqlite3.IntegrityError:
        return jsonify({'status':'error','message':'Error In Registration'}), 400

@app.route("/api/predict",methods=["POST"])
def predict():
    data = request.json
    # ADDED - Keep original data for saving to table
    original_data = data.copy()

    if data["City_Type"]=="Rural":
        data["City_Type"]=0
    elif data["City_Type"]=="Semi-Urban":
        data["City_Type"]=1
    elif data["City_Type"]=="Urban":
        data["City_Type"]=2
    else:
        data["City_Type"]=0

    if data["Gender"]=="Female":
        data["Gender"]=0
    else:
        data["Gender"]=1

    if data["Smoking_Status"]=="Yes":
        data["Smoking_Status"]=1
    else:
        data["Smoking_Status"]=0

    if data["Alcohol_Consumption"]=="Yes":
        data["Alcohol_Consumption"]=1
    else:
        data["Alcohol_Consumption"]=0

    if data["Diabetes"]=="Yes":
        data["Diabetes"]=1
    else:
        data["Diabetes"]=0

    if data["Hypertension"]=="Yes":
        data["Hypertension"]=1
    else:
        data["Hypertension"]=0

    if data["Heart_Disease"]=="Yes":
        data["Heart_Disease"]=1
    else:
        data["Heart_Disease"]=0

    if data["Family_History"]=="Yes":
        data["Family_History"]=1
    else:
        data["Family_History"]=0

    if data["Existing_Insurance"]=="Yes":
        data["Existing_Insurance"]=1
    else:
        data["Existing_Insurance"]=0

    if data["Marital_Status"]=="Married":
        data["Marital_Status"]=0
    else:
        data["Marital_Status"]=1

    if data['Preferred_Coverage']=='Low':
        data['Preferred_Coverage']=1
    elif data['Preferred_Coverage']=='Senior Citizen':
        data['Preferred_Coverage']=2
    else:
        data['Preferred_Coverage']=0

    if data['Exercise_Frequency']=='Low':
        data['Exercise_Frequency']=1
    elif data['Exercise_Frequency']=='Medium':
        data['Exercise_Frequency']=2
    else:
        data['Exercise_Frequency']=0

    if data["Occupation"] == "Business":
        data["Occupation"]=0
    elif data["Occupation"] == "Engineer":
        data["Occupation"]=2
    elif data["Occupation"] == "Farmer":
        data["Occupation"]=3
    elif data["Occupation"] == "Govt Employee":
        data["Occupation"]=4
    elif data["Occupation"] == "Private Employee":
        data["Occupation"]=5
    elif data["Occupation"] == "Student":
        data["Occupation"]=6
    elif data["Occupation"] == "Teacher":
        data["Occupation"]=7
    else:
        data["Occupation"]=1

    if data["Insurance_Company"] == "Aditya Birla Health":
        data["Insurance_Company"]=1
    elif data["Insurance_Company"] == "Bajaj Allianz":
        data["Insurance_Company"]=2
    elif data["Insurance_Company"] == "Care Health":
        data["Insurance_Company"]=3
    elif data["Insurance_Company"] == "HDFC ERGO":
        data["Insurance_Company"]=4
    elif data["Insurance_Company"] == "ICICI Lombard":
        data["Insurance_Company"]=5
    elif data["Insurance_Company"] == "LIC":
        data["Insurance_Company"]=6
    elif data["Insurance_Company"] == "Niva Bupa":
        data["Insurance_Company"]=7
    elif data["Insurance_Company"] == "Reliance Health":
        data["Insurance_Company"]=8
    elif data["Insurance_Company"] == "Star Health":
        data["Insurance_Company"]=9
    elif data["Insurance_Company"] == "ACKO":
        data["Insurance_Company"]=0
    else:
        data["Insurance_Company"]=0

    features = list(data.values())
    print(features)

    try:
        model = joblib.load("health_insurance_18.joblib")
    except FileNotFoundError:
        print("Error : File Not Found")
        model = None

    if model is None:
        return jsonify({"error": "Prediction Model File Is Missing on Server."}), 500

    prediction = model.predict([features])[0]
    if prediction==0:
        prediction="Basic"
    elif prediction==1:
        prediction="Gold"
    elif prediction==2:
        prediction="Platinum"
    elif prediction==3:
        prediction="Silver"

    # ADDED - Save user input + prediction to DB for table view
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO user_predictions (Age,Gender,Marital_Status,Occupation,Annual_Income,BMI,Smoking_Status,Alcohol_Consumption,Exercise_Frequency,Diabetes,Hypertension,Heart_Disease,Family_History,Number_of_Dependents,City_Type,Existing_Insurance,Claim_History,Preferred_Coverage,Premium_Budget,Coverage_Amount,Insurance_Company,Predicted_Plan,Created_At)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,(
            original_data.get('Age'), original_data.get('Gender'), original_data.get('Marital_Status'),
            original_data.get('Occupation'), original_data.get('Annual_Income'), original_data.get('BMI'),
            original_data.get('Smoking_Status'), original_data.get('Alcohol_Consumption'),
            original_data.get('Exercise_Frequency'), original_data.get('Diabetes'),
            original_data.get('Hypertension'), original_data.get('Heart_Disease'),
            original_data.get('Family_History'), original_data.get('Number_of_Dependents'),
            original_data.get('City_Type'), original_data.get('Existing_Insurance'),
            original_data.get('Claim_History'), original_data.get('Preferred_Coverage'),
            original_data.get('Premium_Budget'), original_data.get('Coverage_Amount'),
            original_data.get('Insurance_Company'), prediction,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error saving prediction: {e}")

    return jsonify({'prediction':prediction})

# ADDED - API to show table in view_dataset.py
@app.route("/api/get_predictions",methods=["GET"])
def get_predictions():
    conn = sqlite3.connect(db_name)
    df = pd.read_sql_query("SELECT * FROM user_predictions ORDER BY id DESC", conn)
    conn.close()
    return jsonify(df.to_dict(orient='records'))

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)
    