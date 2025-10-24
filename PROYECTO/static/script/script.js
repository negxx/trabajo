// Elementos del DOM
const carrito = document.getElementById('carrito');
const productosContenedor = document.getElementById('lista-1');
const listaCarrito = document.querySelector('#lista-carrito tbody');
const vaciarCarritoBtn = document.getElementById('vaciar-carrito');
const pagarBtn = document.getElementById('btn-pagar');
const totalCarrito = document.getElementById('total-carrito');

// Inicializar eventos
document.addEventListener('DOMContentLoaded', () => {
    if (productosContenedor) {
        productosContenedor.addEventListener('click', agregarAlCarrito);
        console.log('Contenedor de productos conectado');
    } else {
        console.warn('No se encontró el contenedor con id="lista-1"');
    }

    if (carrito) carrito.addEventListener('click', eliminarDelCarrito);
    if (vaciarCarritoBtn) vaciarCarritoBtn.addEventListener('click', vaciarCarrito);
    if (pagarBtn) pagarBtn.addEventListener('click', procesarPago);
    actualizarTotal();
});

// Agregar producto al carrito
function agregarAlCarrito(e) {
    e.preventDefault();
    if (e.target.classList.contains('agregar-carrito')) {
        const producto = e.target.closest('.product');
        if (!producto) {
            console.warn('No se encontró el contenedor .product');
            return;
        }
        const datos = extraerDatos(producto);
        insertarEnCarrito(datos);
        actualizarTotal();
        console.log(`Producto agregado: ${datos.titulo}`);
    }
}

// Extraer datos del producto
function extraerDatos(producto) {
    return {
        imagen: producto.querySelector('img')?.src || '',
        titulo: producto.querySelector('h3')?.textContent || 'Sin título',
        precio: producto.querySelector('.precio')?.textContent || '$0',
        id: producto.querySelector('.agregar-carrito')?.getAttribute('data-id') || 'sin-id'
    };
}

// Insertar producto en el carrito
function insertarEnCarrito(producto) {
    const fila = document.createElement('tr');
    fila.innerHTML = `
        <td><img src="${producto.imagen}" width="100"></td>
        <td>${producto.titulo}</td>
        <td class="precio-fila">${producto.precio}</td>
        <td><a href="#" class="borrar" data-id="${producto.id}">x</a></td>
    `;
    listaCarrito.appendChild(fila);
}

// Eliminar producto del carrito
function eliminarDelCarrito(e) {
    e.preventDefault();
    if (e.target.classList.contains('borrar')) {
        e.target.closest('tr').remove();
        actualizarTotal();
    }
}

// Vaciar carrito
function vaciarCarrito(e) {
    e.preventDefault();
    listaCarrito.innerHTML = '';
    actualizarTotal();
}

// Calcular total del carrito
function parsearPrecio(texto) {
    if (!texto) return 0;
    let limpio = texto.replace(/[^\d.,-]/g, '').replace(',', '.');
    limpio = limpio.replace(/\.(?=\d{3}(?:\.|$))/g, '');
    const valor = parseFloat(limpio);
    return isNaN(valor) ? 0 : valor;
}

function actualizarTotal() {
    const filas = listaCarrito.querySelectorAll('tr');
    let total = 0;
    filas.forEach(fila => {
        const precio = fila.querySelector('.precio-fila').textContent;
        total += parsearPrecio(precio);
    });
    totalCarrito.textContent = `Total: $${total.toLocaleString('es-AR')}`;
}

// Simular pago (sin guardar en base de datos por ahora)
function procesarPago() {
    const filas = listaCarrito.querySelectorAll('tr');
    if (filas.length === 0) {
        alert('El carrito está vacío. Agregá productos antes de pagar.');
        return;
    }

    const productos = [];
    filas.forEach(fila => {
        const titulo = fila.querySelector('td:nth-child(2)').textContent.trim();
        const precio = parsearPrecio(fila.querySelector('.precio-fila').textContent.trim());
        const imagen = fila.querySelector('img').src;
        productos.push({
            title: titulo,
            unit_price: precio,
            picture_url: imagen
        });
    });

    let resumen = 'Vas a pagar:\n';
    let total = 0;
    productos.forEach(p => {
        resumen += `${p.title} - $${p.unit_price.toLocaleString('es-AR')}\n`;
        total += p.unit_price;
    });
    resumen += `\nTotal: $${total.toLocaleString('es-AR')}`;

    if (confirm(resumen + '\n\n¿Simular pago exitoso?')) {
        fetch('/procesar-pago', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ carrito: productos })
        })
        .then(res => res.json())
        .then(data => {
            console.log(data.mensaje);
            vaciarCarrito(new Event('click'));
            window.location.href = "/pago_exitoso";
        })
        .catch(err => {
            console.error('Error al procesar el pago:', err);
            alert('Hubo un problema al procesar el pago.');
        });
    } else {
        alert('Pago simulado cancelado.');
    }
}