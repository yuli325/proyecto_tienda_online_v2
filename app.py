from flask import Flask
app = Flask(__name__)

# Ruta principal
@app.route('/')
def home():
    return "Bienvenido a Tienda Online – Catálogo y ofertas"

# Ruta dinámica para productos
@app.route('/producto/<nombre>')
def producto(nombre):
    return f"Producto: {nombre} – Disponible para compra."

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)
