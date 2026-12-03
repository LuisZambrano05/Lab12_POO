class Articulo:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self._stock = max(0, stock)

    def vender(self, cantidad):
        if cantidad > 0 and cantidad <= self._stock:
            self._stock -= cantidad
            return True
        return False

    def consultar_stock(self):
        return self._stock


if __name__ == '__main__':
    articulo = Articulo('Sensor', 3)
    print('¿Venta de 5 permitida?', articulo.vender(5))
    print('Stock final (esperado: 3):', articulo.consultar_stock())

    print('¿Venta de 2 permitida?', articulo.vender(2))
    print('Stock final (esperado: 1):', articulo.consultar_stock())

    articulo_sin_stock = Articulo('Cable', 0)
    print('¿Venta con stock 0 permitida?', articulo_sin_stock.vender(1))
    print('Stock final (esperado: 0):', articulo_sin_stock.consultar_stock())
