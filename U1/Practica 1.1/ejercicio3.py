def presentar_persona(nombre = "Usuario", edad = None, *aficiones) :
    mensaje = f"{nombre} tiene {edad} años "
    if aficiones:
        mensaje += "y le gusta: " + ", " .join(aficiones)
    print(mensaje)
presentar_persona("Alex", 20, "entrenar", "jugar videojuegos")