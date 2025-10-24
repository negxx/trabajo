from flask import Flask, render_template, request, jsonify, url_for
from flask_sqlalchemy import SQLAlchemy
import json

# Crear la app
app = Flask(__name__, static_folder='static', template_folder='templates')

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:zero94132751@localhost/ecommerce'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy
db = SQLAlchemy(app)

# Modelos de datos
class Pedido(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100))
    precio = db.Column(db.Float)
    imagen = db.Column(db.String(255))

class Pago(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=db.func.current_timestamp())
    total = db.Column(db.Float)
    productos = db.Column(db.Text)  # Guardamos como JSON plano

# Rutas principales
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/producto')
def producto():
    productos = [
        {'id': 1, 'nombre': 'Camisa Elisyum', 'precio': 200, 'imagen': 'img/1.png'},
        {'id': 2, 'nombre': 'Pantalón Elisyum', 'precio': 250, 'imagen': 'img/2.png'},
        {'id': 3, 'nombre': 'Saco Elisyum', 'precio': 300, 'imagen': 'img/3.png'},
        {'id': 4, 'nombre': 'Zapatos Elisyum', 'precio': 350, 'imagen': 'img/4.png'}
    ]
    return render_template('producto.html', productos=productos)

@app.route('/promociones')
def promociones():
    return render_template('promociones.html')

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/contactos')
def contactos():
    return render_template('contactos.html')

@app.route('/formas_pago')
def formas_pago():
    return render_template('formas_pago.html')

@app.route('/envio')
def envio():
    return render_template('envio.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

@app.route('/cambios')
def cambios():
    return render_template('cambios.html')

@app.route('/arrepentimiento')
def arrepentimiento():
    return render_template('arrepentimiento.html')

@app.route('/privacidad')
def privacidad():
    return render_template('privacidad.html')

@app.route('/terminos')
def terminos():
    return render_template('terminos.html')

@app.route('/pago_exitoso')
def pago_exitoso():
    return render_template('pago_exitoso.html')

# Ruta para ver pedidos desde la base de datos
@app.route('/pedidos')
def ver_pedidos():
    pedidos = Pedido.query.all()
    return render_template('pedidos.html', pedidos=pedidos)

# Ruta alternativa de pedidos (mock)
@app.route('/pedidos_mock')
def pedidos_mock():
    pedidos = [
        {"titulo": "Camisa blanca", "precio": 2500, "imagen": url_for('static', filename='img/1.png')},
        {"titulo": "Pantalón negro", "precio": 3200, "imagen": url_for('static', filename='img/2.png')}
    ]
    return render_template('pedidos.html', pedidos=pedidos)

# Ruta para ver pagos registrados
@app.route('/pagos')
def ver_pagos():
    pagos_raw = Pago.query.order_by(Pago.fecha.desc()).all()
    pagos = []

    for pago in pagos_raw:
        productos = json.loads(pago.productos)
        pagos.append({
            "id": pago.id,
            "fecha": pago.fecha,
            "total": pago.total,
            "productos": productos
        })

    return render_template('pagos.html', pagos=pagos)

# Ruta para procesar el pago
@app.route('/procesar-pago', methods=['POST'])
def procesar_pago():
    datos = request.get_json()
    carrito = datos.get('carrito', [])
    print("Carrito recibido:", carrito)

    total = 0
    productos_json = []

    for item in carrito:
        nuevo_pedido = Pedido(
            titulo=item['title'],
            precio=item['unit_price'],
            imagen=item['picture_url']
        )
        db.session.add(nuevo_pedido)

        productos_json.append({
            "titulo": item['title'],
            "precio": item['unit_price'],
            "imagen": item['picture_url']
        })
        total += item['unit_price']

    nuevo_pago = Pago(
        total=total,
        productos=json.dumps(productos_json, ensure_ascii=False)
    )
    db.session.add(nuevo_pago)

    db.session.commit()
    return jsonify({"mensaje": "Pago procesado correctamente"})

@app.route('/test')
def test():
    return render_template('test.html')

# Ejecutar la app
if __name__ == '__main__':
    app.run(debug=True)