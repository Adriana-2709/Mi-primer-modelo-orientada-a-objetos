# Programa: Clase Libro
# Autora: Adriana Abigail Almeida Aguilar


class Libro:
    def __init__(self, titulo, autor, paginas):
        # Atributos
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    # Método 1: mostrar los datos del libro
    def mostrar_datos(self):
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas}")

    # Método 2: calcular los días de lectura según las páginas por día
    def dias_de_lectura(self, paginas_por_dia):
        dias = self.paginas / paginas_por_dia
        print(f"Leyendo {paginas_por_dia} páginas al día, terminarás '{self.titulo}' en {dias:.0f} días.")


# Creación de objetos
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

# Uso de los objetos
libro1.mostrar_datos()
libro1.dias_de_lectura(30)

libro2.mostrar_datos()
libro2.dias_de_lectura(20)