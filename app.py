''' Objectives
Set up a Flask project with pipenv
Install dependencies in a virtual environment
Create a basic Flask application
Define simple routes

/ → returns Welcome to Flask
/about → returns This is my first Flask app
/contact → returns Contact page

'''

from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return 'Welcome to Flask'
@app.route('/about')
def about():
    return 'This is my first Flask app'
@app.route('/contact')
def contact():
    return 'Contact page'   
if __name__ == '__main__':
    app.run(debug=True)

