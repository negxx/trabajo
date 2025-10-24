from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db=SQLAlchemy()

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float)
    imagen = db.Column(db.String(255))

class Venta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    total = db.Column(db.Float)
    metodo_pago = db.Column(db.String(50))
    pedidos = db.relationship('Pedido', backref='venta')

class Pedido(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100))
    precio = db.Column(db.Float)
    imagen = db.Column(db.String(255))
    venta_id = db.Column(db.Integer, db.ForeignKey('venta.id'))