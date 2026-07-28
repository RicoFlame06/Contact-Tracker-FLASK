# import flast module
from flask import Flask, render_template  

# instance of flask application
app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')  # 2. Render your HTML file



@app.route('/add')
def addContact():
    return render_template('addContact.html')


@app.route('/view')
def viewContact():
    return render_template('viewContact.html')


@app.route('/edit')
def editContact():
    return render_template('editContact.html')


@app.route('/delete')
def deleteContact():
    return render_template('deleteContact.html')




if __name__ == '__main__':  
   app.run()