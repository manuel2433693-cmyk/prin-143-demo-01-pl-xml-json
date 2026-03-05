import py_serializable


@py_serializable.serializable_class
class Retail:
    def __init__(self, *, brandName: str, prodID: str, price: float, description: str, category: str, stock: str) -> None:
        self._brandName = brandName
        self._prodID = prodID
        self._price = price
        self._description = description
        self._category = category
        self._stock = stock

    @property
    def brandName(self) -> str:
        return self._brandName

    @property
    def prodID(self) -> int:
        return self._prodID

    @property
    def price(self) -> float:
        return self._price

    @property
    def description(self) -> str:
        return self._description

    @property
    def category(self) -> str:
        return self._category
    
    @property
    def stock(self) -> int:
        return self._stock