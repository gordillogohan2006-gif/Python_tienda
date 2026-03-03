# Línea 14 en adelante:
def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    items_carrito = []
    total = 0
    for p_id, cantidad in carrito.items():
        try:
            p = Producto.objects.get(id=p_id) # Esta es la línea clave
            subtotal = p.precio * cantidad
            total += subtotal
            items_carrito.append({'producto': p, 'cantidad': cantidad, 'subtotal': subtotal})
        except Producto.DoesNotExist:
            continue # Si el producto se borró de la base, ignora el error
    return render(request, 'carrito.html', {'items': items_carrito, 'total': total})