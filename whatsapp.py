from flask import *
import pymysql
import os

app= Flask(__name__)
app.config['UPLOAD_FOLDER']='static/images'

@app.route("/api/register",methods=["POST"])
def signup():
    username=request.form["username"]
    phone=request.form["phone"]
    bio=request.form["bio"]
    dp=request.form["dp"]

    connection=pymysql.connect("localhost",user="root",password="",database="whatsapp")
    cursor=connection.cursor()

    filename=dp.filename
    dp_path=os.path.join(app.config['UPLOAD_FOLDER'],filename)
    dp.save(dp_path)

    return jsonify({"message":"login successful"})

if __name__=='__main__':
    app.run(debug=True)
