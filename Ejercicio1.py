def procesar_inventario(productos):
    pedidos_urgentes = []
    valor_total = 0
    
    for producto in productos:
        nombre = producto["nombre"]
        stock = producto["stock"]
        precio = producto["precio"]
        
        # 1. Identificar productos con poco stock (menor a 5)
        if stock < 5:
            pedidos_urgentes.append(nombre)
            
        # 2. Calcular valor total del inventario
        valor_total = valor_total + (stock * precio)
        
        # 3. Marcar como "Premium" si cuesta más de 100
        if precio > 100:
            producto["categoria"] = "Premium"
            
    return pedidos_urgentes, valor_total