import os
import sys
from flask import Flask
from firebase_functions import https_fn
from firebase_admin import initialize_app
from flask_cors import CORS

# Inicialize o Firebase Admin SDK
initialize_app()

# Adicione o diretório raiz do seu projeto ao sys.path
# para que os módulos src.models e src.routes possam ser importados
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

from src.models.user import db
from src.routes.user import user_bp
from src.routes.blog import blog_bp
from src.routes.video import video_bp
from src.routes.course import course_bp

app = Flask(__name__)
CORS(app) # Adicione esta linha para habilitar CORS para todas as rotas
app.config["SECRET_KEY"] = "asdf#FGSgvasgf$5$WGT"

app.register_blueprint(user_bp, url_prefix="/api")
app.register_blueprint(blog_bp, url_prefix="/api")
app.register_blueprint(video_bp, url_prefix="/api")
app.register_blueprint(course_bp, url_prefix="/api")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)
with app.app_context():
    db.create_all()

@https_fn.on_request()
def api(request):
    with app.request_context(request.environ):
        return app.full_dispatch_request()

