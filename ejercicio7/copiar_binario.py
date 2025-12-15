def copiar_archivo_binario(origen, destino):
    with open(origen, "rb") as archivo_origen:
        contenido = archivo_origen.read()
    
    with open(destino, "wb") as archivo_destino:
        archivo_destino.write(contenido)
    
    print(f"Archivo binario copiado de '{origen}' a '{destino}'")

with open("imagen_origen.bin", "wb") as f:
    f.write(b'\x89PNG\r\n\x1a\n\x00\x00')

copiar_archivo_binario("imagen_origen.bin", "imagen_copia.bin")

with open("imagen_copia.bin", "rb") as f:
    print("\nPrimeros bytes del archivo copiado:")
    print(f.read())