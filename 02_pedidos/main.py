from pedido import Pedido
from producto import Producto


def main() -> None:
    p1 = Producto("Teclado mecánico", 75.50)
    p2 = Producto("Mouse inalámbrico", 34.50)

    pedido = Pedido("Ana Gómez")
    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    print(f"Total calculado: ${pedido.calcular_total():.2f}")
    print("-" * 30)
    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()