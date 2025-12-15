class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True
    
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"El libro '{self.titulo}' ha sido prestado exitosamente")
            return True
        else:
            print(f"El libro '{self.titulo}' NO está disponible (ya fue prestado)")
            return False
    
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"El libro '{self.titulo}' ha sido devuelto exitosamente")
            return True
        else:
            print(f"El libro '{self.titulo}' ya estaba disponible (no estaba prestado)")
            return False

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanioMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanioMB = tamanioMB
    
    def prestar(self):
        print(f"El libro digital '{self.titulo}' siempre está disponible (formato {self.formato})")
        return True

class Biblioteca:
    def __init__(self):
        self.libros = []
    
    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"Libro '{libro.titulo}' agregado a la biblioteca")
    
    def listar_libros(self):
        print("\n=== LISTA DE LIBROS ===")
        if len(self.libros) == 0:
            print("No hay libros en la biblioteca")
        for libro in self.libros:
            estado = "Disponible" if libro.disponible else "NO Disponible (Prestado)"
            if isinstance(libro, LibroDigital):
                print(f"{libro.titulo} - {libro.autor} ({libro.anio}) - {estado} - Digital {libro.formato}")
            else:
                print(f"{libro.titulo} - {libro.autor} ({libro.anio}) - {estado}")
        print()
    
    def buscar_por_autor(self, autor):
        print(f"\n=== LIBROS DE {autor} ===")
        encontrados = [libro for libro in self.libros if autor.lower() in libro.autor.lower()]
        if encontrados:
            for libro in encontrados:
                estado = "Disponible" if libro.disponible else "NO Disponible"
                print(f"{libro.titulo} ({libro.anio}) - {estado}")
        else:
            print("No se encontraron libros de este autor")
        print()
    
    def prestar_libro(self, titulo):
        titulo_buscar = titulo.strip().lower()
        for libro in self.libros:
            titulo_libro = libro.titulo.strip().lower()
            if titulo_libro == titulo_buscar:
                libro.prestar()
                return
        print(f"No se encontró el libro '{titulo}' en la biblioteca")
    
    def devolver_libro(self, titulo):
        titulo_buscar = titulo.strip().lower()
        for libro in self.libros:
            titulo_libro = libro.titulo.strip().lower()
            if titulo_libro == titulo_buscar:
                libro.devolver()
                return
        print(f"No se encontró el libro '{titulo}' en la biblioteca")

biblioteca = Biblioteca()

libro1 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", 1967)
libro2 = Libro("Don Quijote", "Miguel de Cervantes", 1605)
libro3 = Libro("1984", "George Orwell", 1949)

libroDigital1 = LibroDigital("Python para todos", "Allen Downey", 2015, "PDF", 5.2)
libroDigital2 = LibroDigital("Clean Code", "Robert Martin", 2008, "EPUB", 3.8)

biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)
biblioteca.agregar_libro(libroDigital1)
biblioteca.agregar_libro(libroDigital2)

print("\n*** BIENVENIDO AL SISTEMA DE BIBLIOTECA ***")

while True:
    print("\n=== MENU PRINCIPAL ===")
    print("1. Listar todos los libros")
    print("2. Prestar un libro")
    print("3. Devolver un libro")
    print("4. Buscar libros por autor")
    print("5. Agregar libro fisico")
    print("6. Agregar libro digital")
    print("7. Salir")
    
    opcion = input("\nIngrese una opcion: ")
    
    if opcion == "1":
        biblioteca.listar_libros()
    
    elif opcion == "2":
        titulo = input("Ingrese el titulo del libro a prestar: ")
        biblioteca.prestar_libro(titulo)
    
    elif opcion == "3":
        titulo = input("Ingrese el titulo del libro a devolver: ")
        biblioteca.devolver_libro(titulo)
    
    elif opcion == "4":
        autor = input("Ingrese el nombre del autor: ")
        biblioteca.buscar_por_autor(autor)
    
    elif opcion == "5":
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        anio = int(input("Año: "))
        nuevo_libro = Libro(titulo, autor, anio)
        biblioteca.agregar_libro(nuevo_libro)
    
    elif opcion == "6":
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        anio = int(input("Año: "))
        formato = input("Formato (PDF/EPUB): ")
        tamanio = float(input("Tamaño en MB: "))
        nuevo_libro = LibroDigital(titulo, autor, anio, formato, tamanio)
        biblioteca.agregar_libro(nuevo_libro)
    
    elif opcion == "7":
        print("\nGracias por usar el sistema de biblioteca. Hasta luego!")
        break
    
    else:
        print("Opcion invalida. Por favor ingrese un numero del 1 al 7")
        