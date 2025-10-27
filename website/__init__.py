from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS

db = SQLAlchemy()
DB_NAME = "database.db"

login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'jfdghuoifwsdaghufedhgufhdf'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    
  
    CORS(app, resources={r"/*": {"origins": ["http://localhost:8080"]}}, supports_credentials=True)

    from .views import views
    from . import models
    from .auth import auth as auth_bp

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth_bp, url_prefix='/')


    @login_manager.user_loader
    def load_user(user_id):
        try:
            return models.User.query.get(int(user_id))
        except Exception:
            return None

    with app.app_context():
        db.create_all()

    return app