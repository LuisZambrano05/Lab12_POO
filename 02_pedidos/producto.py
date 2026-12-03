class Producto:
    def __init__(self, nombre: str, precio: float):
        if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser un número mayor que 0.")
        self.nombre = nombre
        self.precio = float(precio)

    def mostrar_info(self) -> str:
        return f"{self.nombre}: ${self.precio:.2f}"