from app import app, db

with app.app_context():
    db.create_all()
from app import app, db, Pedido

with app.app_context():
    print(Pedido.__tablename__)  # Debería imprimir "pedido"
    db.create_all()
    print("Tablas creadas")
from app import app, db

with app.app_context():
    try:
        db.create_all()
        print("Tablas creadas")
    except Exception as e:
        print("Error al crear tablas:", e)