import biblioteca as b

from biblioteca import Libro, Biblioteca
def test_busqueda_inexistente():
    b = Biblioteca()
    assert b.buscar_por_titulo(X) is None

if __name__ == "__main__":
    mi_biblioteca = b.Biblioteca()
    libro1 = b.Libro("La Biblia", "Apostoles", 1989)
    libro2 = b.Libro("El patito feo", "Lucas Maxwell", 1890)
    libro3 = b.Libro("Aprende a aprender", "Jose Gregorio Vera", 1978)

    mi_biblioteca.agregar_libro(libro1)
    mi_biblioteca.agregar_libro(libro2)
    mi_biblioteca.agregar_libro(libro3)

    encontrado = mi_biblioteca.buscar_por_titulo("La Biblia")
    print("Encontrado:", encontrado.mostrar_info() if encontrado else "No encontrado")
    print("Libros disponibles:", [l.titulo for l in mi_biblioteca.listar_disponibles()])

    exito_1 = mi_biblioteca.prestar_por_titulo("La Biblia")
    print("¿Se prestó 'La Biblia'?:", exito_1)
    print("Disponibles tras préstamo:", [l.titulo for l in mi_biblioteca.listar_disponibles()])

    exito_repetido = mi_biblioteca.prestar_por_titulo("La Biblia")
    print("¿Se prestó 'La Biblia' de nuevo?:", exito_repetido)
    exito_inexistente = mi_biblioteca.prestar_por_titulo("Don Quijote")
    print("¿Se prestó 'Don Quijote' (inexistente)?:", exito_inexistente)