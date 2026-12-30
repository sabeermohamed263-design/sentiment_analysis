import joblib
from preprocess import process_review
from flask import Flask,request,jsonify

app=Flask(__name__)

model=joblib.load("model.joblib") #loading the saved model
#vectorizer=joblib.load("vectorizer.joblib") #loading the saved TF-IDF vectorizer

@app.route("/predict",methods=["POST"]) #whenever user POSTs data to "/predict", call this function.
def predict():

    data=request.get_json() #reading the incoming json data.

    reviews=data["reviews"] #extract the review from the dictionary

    process_rev=process_review(reviews) #preprocess the review post

    prediction=model.predict([process_rev]) #predict the sentiment

    return jsonify({"prediction":"positive" if prediction[0]==1 else "negative"}) #output the sentiment.
    #jsonify is used to convert python dict to JSON object

@app.route("/health",methods=["GET"]) #used to check if the server is runnning. it'll output{"status":"ok"} if server is running.
def health():
    return jsonify({"status":"server is running!"})

if __name__=="__main__":
    #app.run(debug=True,host="0.0.0.0",port=5000) #host:0.0.0.0 means any computer can connect to this host
    import os
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)),debug=True)