from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante
# Crear restaurante
mi_restaurante = Restaurante()
platillo1 = Platillo(
    "Hamburguesa",
    10.00,
    True,
    1200
)
platillo2 = Platillo(
    "Sushi",
    15.75,
    True,
    850
)
bebida1 = Bebida(
    "Coca Cola",
    1.50,
    True,
    500
)
bebida2 = Bebida(
    "Agua Mineral",
    1.25,
    True,
    350
)
mi_restaurante.agregar_producto(platillo1)
mi_restaurante.agregar_producto(platillo2)
mi_restaurante.agregar_producto(bebida1)
mi_restaurante.agregar_producto(bebida2)

platillo1.cambiar_precio(13.50)
mi_restaurante.mostrar_productos()