from flask import Flask
from flask_cors import CORS
from auth import login
from floor import floor_bp
from room import room_bp
from resident import resident_bp

app = Flask(__name__)

# Allow requests from frontent
CORS(app) 

# Login route
app.add_url_rule('/login', 'login', login, methods=['POST'])

# Register Blueprints
app.register_blueprint(floor_bp)
app.register_blueprint(room_bp)
app.register_blueprint(resident_bp)

if __name__ == '__main__':
    app.run(debug=True)