# Task1: Demo flask application 
# Date: 21/03/2024 
# File Name: app.py 
# Author_Name: MD NAZEER HUSSAIN

# Import the Flask and OS python modules  
from flask import Flask, render_template
import os

# Create the application object by calling Flask constructor 
app = Flask(__name__)

# Map the URL request to the response
@app.route('/')
# Define the function to generate the response for the request
def home():
    # Generate HTML response to the user from templates folder
    return render_template('index.html')

# Control and start the execution of the application
if __name__ == "__main__":
    # Get the port number of the web server, default 5000
    port = int(os.environ.get('PORT', 5000))
    # Run the application by calling the run method
    app.run(debug=True, host='0.0.0.0', port=port)
