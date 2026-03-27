# Import Flask for creating the web application
# Import jsonify for returning JSON responses from routes
from flask import Flask, jsonify

# Import CORS helpers from Flask-CORS
# CORS allows your API to be accessed from different origins (domains)
from flask_cors import CORS

# Factory function to create a Flask application instance
# test_config can be used to provide different configurations for testing
def create_app(test_config=None):
    # Create the Flask application instance
    # instance_relative_config=True allows configuration files in a separate instance folder
    app = Flask(__name__, instance_relative_config=True)

    # Enable Cross-Origin Resource Sharing (CORS) for the entire application
    # This allows requests from any origin by default
    CORS(app)

    # Modify every response after the route handler executes
    @app.after_request
    def after_request(response):
        # Allow the client to send these headers in their requests
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization')

        # Allow these HTTP methods for CORS preflight requests
        response.headers.add('Access-Control-Allow- Methods', 'GET, POST, PATCH, DELETE, OPTIONS')

        return response

    # Define a simple route for the root URL
    @app.route('/')
    def hello_world():
        # Return a JSON response with a greeting message
        return jsonify({'message':'HELLO, WORLD!'})

    # Return the Flask app instance to be run by 'flask run'
return app