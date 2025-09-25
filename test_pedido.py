import pytest
from unittest.mock import Mock
from pedido import Pedido, ServicioDePago


def test_pago_exitoso():
    # Arrange
    servicio_mock = Mock(spec=ServicioDePago)
    servicio_mock.procesar_pago.return_value = True
    pedido = Pedido(servicio_mock)

    # Act
    resultado = pedido.pagar(100)

    # Assert
    assert resultado == "Pago exitoso"
    assert pedido.pagado is True
    servicio_mock.procesar_pago.assert_called_once_with(100)


def test_pago_rechazado():
    servicio_mock = Mock(spec=ServicioDePago)
    servicio_mock.procesar_pago.return_value = False
    pedido = Pedido(servicio_mock)

    resultado = pedido.pagar(200)

    assert resultado == "Pago rechazado"
    assert pedido.pagado is False


def test_monto_invalido():
    servicio_mock = Mock(spec=ServicioDePago)
    pedido = Pedido(servicio_mock)

    with pytest.raises(ValueError):
        pedido.pagar(0)
