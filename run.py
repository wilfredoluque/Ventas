from flask import Flask, request, url_for, redirect, session, render_template, flash
from controllers import usuario_controller, cliente_controller, producto_controller, venta_controller, login_controller
from models.database import db

app = Flask(__name__)
app.secret_key = "tu_clave_super_secreta_aqui"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ventas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(usuario_controller.usuario_bp)
app.register_blueprint(cliente_controller.cliente_bp)
app.register_blueprint(producto_controller.producto_bp)
app.register_blueprint(venta_controller.venta_bp)
app.register_blueprint(login_controller.login_bp)

@app.context_processor
def inject_active_path():
    def is_active(path):
        return 'active' if request.path == path else ''
    return dict(is_active=is_active)

@app.route("/")
def home():
    if "usuario_id" not in session:
        return redirect(url_for("login.login"))
    return render_template("home.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
