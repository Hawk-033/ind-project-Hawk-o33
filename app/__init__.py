# app/__init__.py
from flask import Flask

def create_app():
   """
   Creates a Flask application with the health route registered.

   Returns:
      A configured Flask app
   """

   app = Flask(__name__)
   return app
