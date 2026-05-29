from flask import Flask,render_template,request,redirect
from db import Database
from api import API
import json

app=Flask(__name__)
dbo= Database()
apio=API()
@app.route('/')
def index():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration',methods=['post'])
def perform_registration():
    name=request.form.get('userName')
    email=request.form.get('userEmail')
    password=request.form.get('userPassword')
    response=dbo.insert(name,email,password)
    if response:
        return render_template('login.html',message="Registarion Successful.Kindly Login to proceed.",message_type='success')
    else:
        return render_template('register.html',message="Email Already Exists!")
    
@app.route('/perform_login',methods=['post'])
def perform_login():
    email=request.form.get('userEmail')
    password=request.form.get('userPassword')
    response=dbo.search(email,password)
    if(response):
        return redirect('/home')

    else:
        return render_template('login.html',message="Login Failed",message_type='error')
    
@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/ner')
def ner():
    return render_template('ner.html')

@app.route('/perform_ner',methods=['post'])
def perform_ner():
    ner_input=request.form.get('inputNER')
    response=apio.ner(ner_input)


    
    return render_template('ner.html',message=response)

@app.route('/sentiment_analysis')
def sentiment_analysis():
    return render_template('sentiment.html')

@app.route('/perform_sentiment',methods=['post'])
def perform_sentiment():
    text=request.form.get('inputSenti')
    response=apio.sentiment_analysis(text)
    return render_template('sentiment.html',message=response)

@app.route('/abuse_Detection')
def abuse_detection():
    return render_template('abuse.html')

@app.route('/perform_abuseDetection',methods=['post'])
def perform_abuseDetection():
    text=request.form.get('inputAbuse')
    response=apio.abuse_detection(text)
    return render_template('abuse.html',message=response)









app.run(debug=True)
