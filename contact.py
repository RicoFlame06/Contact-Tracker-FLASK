from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/add", methods=["GET", "POST"])
def addContact():

    if request.method == "POST":
        # Grabbing form fields matching your HTML 'name' attributes
        name = request.form["name"]
        email = request.form["email"]
        number = request.form["number"]

        # Connecting to the database
        connection = sqlite3.connect("contacts.db")
        cursor = connection.cursor()

        # Running the exact insert query matching your database table layout
        cursor.execute(
            "INSERT INTO contacts (name, email, number) VALUES (?, ?, ?)",
            (name, email, number)
        )

        connection.commit()
        connection.close()  

        return redirect("/view")

    return render_template('addContact.html')




@app.route("/view", methods=["GET"])
def viewContact():  

    connection = sqlite3.connect('contacts.db')
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM contacts")
    contacts_data = cursor.fetchall()

    connection.close()
    contacts_data =""

    return render_template("viewContact.html", contacts=contacts_data)



@app.route("/edit")
def editContact():
    return render_template("editContact.html")

@app.route("/delete")
def deleteContact():
    return render_template("deleteContact.html")

if __name__ == '__main__':  
    # Debug mode is now fully activated to catch any sneaky issues
    app.run(debug=True)
