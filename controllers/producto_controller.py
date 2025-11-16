
from flask import request,redirect,url_for,Blueprint

from models.producto_model import Producto
from views import producto_view

producto_bp = Blueprint('producto',__name__,url_prefix="/productos")


@producto_bp.route("/")
def index():
    #recupera todos los registros de ususarios
    productos= Producto.get_all()
    return producto_view.list(productos)
@producto_bp.route("/create", methods=['GET','POST'])
def create():
    print("Entrando a /create")  # debug 1
    if request.method == 'POST':
        print("POST recibido")  # debug 2
        descripcion=request.form['descripcion']
        precio=request.form['precio']
        stock=request.form['stock']
        print(descripcion,precio,stock)  # debug 3

        producto = Producto(descripcion,precio,stock)
        producto.save()
        print("producto guardado")  # debug 4
        return redirect(url_for('producto.index'))
    return producto_view.create()



@producto_bp.route("/edit/<int:id>",methods=['GET','POST'])
def edit(id):
    producto=Producto.get_by_id(id)
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        precio = request.form['precio']
        stock = request.form['stock']
        #actualizar
        producto.update(descripcion=descripcion,precio=precio,stock=stock)
        return redirect(url_for('producto.index'))
    return producto_view.edit(producto)

@producto_bp.route("/delete/<int:id>")
def delete(id):
    producto= Producto.get_by_id(id)
    producto.delete()
    return redirect(url_for('producto.index'))