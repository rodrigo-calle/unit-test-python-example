class ServicioDePago:
    def procesar_pago(self, monto: float) -> bool:
        """
        Simula un servicio externo de pago (API, banco, etc.)
        """
        raise NotImplementedError("Este método debe conectarse a un servicio real")


class Pedido:
    def __init__(self, servicio_pago: ServicioDePago):
        self.servicio_pago = servicio_pago
        self.pagado = False

    def pagar(self, monto: float) -> str:
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")

        exito = self.servicio_pago.procesar_pago(monto)
        if exito:
            self.pagado = True
            return "Pago exitoso"
        else:
            return "Pago rechazado"
