from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def updateContact(name, email, number, contact_id):
    # Connecting to the database
    connection = sqlite3.connect("contacts.db")
    cursor = connection.cursor()
    cursor.execute('UPDATE users SET name = ?, email = ?, number = ? WHERE contact_id = ?',(name, email, number, contact_id))
    connection.commit()
    connection.close()  


@app.route("/")
def home():
    return render_template('index.html')


###################################################
########### ADD CONTACT #####################################
###################################################


@app.route("/add", methods=["GET", "POST"])
def addContact():

    # Connecting to the database
    connection = sqlite3.connect("contacts.db")
    cursor = connection.cursor()

    if request.method == "POST":
        # Grabbing form fields matching your HTML 'name' attributes
        name = request.form["name"]
        email = request.form["email"]
        number = request.form["number"]



        # Running the exact insert query matching your database table layout
        cursor.execute(
            "INSERT INTO contacts (name, email, number) VALUES (?, ?, ?)",
            (name, email, number)
        )

        connection.commit()
        connection.close()  


    return render_template('addContact.html')


###################################################
########### VIEW CONTACT #####################################
###################################################


@app.route("/view", methods=["GET"])
def viewContact():  
    
    connection = sqlite3.connect('contacts.db')
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM contacts")
    contacts_data = cursor.fetchall()

    connection.close()

    return render_template("viewContact.html", contacts=contacts_data)

###################################################
########### EDIT CONTACT #####################################
###################################################






@app.route("/updateContact/<int:id>", methods=["POST", "GET"])
def editContact(contact_id):

    
    if request.method == "POST":
        # Grabbing form fields matching your HTML 'name' attributes
        name = request.form["name"]
        email = request.form["email"]
        number = request.form["number"]
        updateContact(contact_id, name, email, number)

    # Connecting to the database
    connection = sqlite3.connect("contacts.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM contacts WHERE contact_id = ?",(contact_id,))
    contacts_data = cursor.fetchone()
    connection.close()
    return render_template("editContact.html", contacts=contacts_data)






###################################################
########### DELETE CONTACT #####################################
###################################################

@app.route("/delete")
def deleteContact():
    return render_template("deleteContact.html")

if __name__ == '__main__':  
    # Debug mode is now fully activated to catch any sneaky issues
    app.run(debug=True)
