from flask import Flask, jsonify
from routes import *

app = Flask(__name__)
# Permet d'afficher les données dans l'ordre que l'on souhaite
app.json.sort_keys = False
app.json.client_encoding = "UTF-8"

# Enregistrement de tous les Blueprints (CRUD et requêtes spécifiques)
app.register_blueprint(requirements_bp)
app.register_blueprint(testers_bp)
app.register_blueprint(tests_bp)
app.register_blueprint(campaigns_bp)
app.register_blueprint(tests_set_bp)
app.register_blueprint(plans_bp)
app.register_blueprint(stages_bp)
app.register_blueprint(requirement_tests_bp)
app.register_blueprint(test_passages_bp)
app.register_blueprint(stage_passages_bp) 

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "Home_msg": "API de gestion de tests fonctionnels"
    }), 200

if __name__ == "__main__":
    app.run(debug=True)
