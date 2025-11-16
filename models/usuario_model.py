from werkzeug.security import generate_password_hash, check_password_hash
from models.database import db

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    username = db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), nullable=False)

    def __init__(self, nombre, username, password, rol):
        self.nombre = nombre
        self.username = username
        self.set_password(password)
        self.rol = rol

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    @staticmethod
    def get_all():
        return Usuario.query.all()

    @staticmethod
    def get_by_id(id):
        return Usuario.query.get(id)

    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, nombre, username, password, rol):
        self.nombre = nombre
        self.username = username
        self.set_password(password)
        self.rol = rol
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
