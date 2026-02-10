from flask import Flask, render_template, request, redirect, flash, send_file
import os
from cryptography.fernet import Fernet

# 1️⃣ Create the Flask app
app = Flask(__name__)
app.secret_key = "supersecretkey"

# 2️⃣ Now you can define routes
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "admin":
            return redirect("/upload")
        else:
            flash("Invalid username or password!", "error")
    return render_template("login.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    # Upload code here
    return render_template("upload.html")

@app.route("/download", methods=["GET", "POST"])
def download():
    # Download code here
    return render_template("download.html")

# 3️⃣ Run the app at the end
if __name__ == "__main__":
    app.run(debug=True)
