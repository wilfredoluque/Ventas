from flask import request,redirect,url_for,Blueprint

from models.cliente_model import Cliente
from views import cliente_view

cliente_bp = Blueprint('cliente',__name__,url_prefix="/clientes")


@cliente_bp.route("/")
def index():
    #recupera todos los registros de ususarios
    clientes= Cliente.get_all()
    return cliente_view.list(clientes)
@cliente_bp.route("/create", methods=['GET','POST'])
def create():
    print("Entrando a /create")  # debug 1
    if request.method == 'POST':
        print("POST recibido")  # debug 2
        nombre=request.form['nombre']
        email=request.form['email']
        telefono=request.form['telefono']
        print(nombre,email,telefono)  # debug 3

        cliente = Cliente(nombre,email,telefono)
        cliente.save()
        print("Cliente guardado")  # debug 4
        return redirect(url_for('cliente.index'))
    return cliente_view.create()



@cliente_bp.route("/edit/<int:id>",methods=['GET','POST'])
def edit(id):
    cliente=Cliente.get_by_id(id)
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        #actualizar
        cliente.update(nombre=nombre,email=email,telefono=telefono)
        return redirect(url_for('cliente.index'))
    return cliente_view.edit(cliente)

@cliente_bp.route("/delete/<int:id>")
def delete(id):
    cliente= Cliente.get_by_id(id)
    cliente.delete()
    return redirect(url_for('cliente.index'))