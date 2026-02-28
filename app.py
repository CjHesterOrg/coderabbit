from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/goodbye", methods=["GET"])
def index():


    return '''
        <h1>Welcome!</h1>
       
    '''

if __name__ == "__main__":
    import os
    app.run(debug=os.getenv('FLASK_DEBUG', 'False').lower() == 'true')
