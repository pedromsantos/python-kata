from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from smelly_shopping_cart.domain.models.product import Product


@dataclass
class LineItem:
    product: Product
    quantity: int
