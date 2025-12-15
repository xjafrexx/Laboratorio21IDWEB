def copiar_archivo_texto(origen, destino):
    with open(origen, "r") as archivo_origen:
        contenido = archivo_origen.read()
    
    with open(destino, "w") as archivo_destino:
        archivo_destino.write(contenido)
    
    print(f"Archivo copiado de '{origen}' a '{destino}'")

with open("archivo_origen.txt", "w") as f:
    f.write("Esta es la primera linea\n")
    f.write("Esta es la segunda linea\n")
    f.write("Esta es la tercera linea\n")

copiar_archivo_texto("archivo_origen.txt", "archivo_copia.txt")

with open("archivo_copia.txt", "r") as f:
    print("\nContenido del archivo copiado:")
    print(f.read())