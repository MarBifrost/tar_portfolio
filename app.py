from flask import Flask
from config import Config
from models import db
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from flask_babel import Babel


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
migrate = Migrate(app, db)


login_manager = LoginManager(app)
csrf = CSRFProtect(app)
babel = Babel(app)


@app.route('/')
def home():
    return "Tariel's Portfolio"



if __name__ == "__main__":
    app.run(debug=True)