import py_serializable

@py_serializable.serializable_class
class Entertainment:
    def __init__(self, *, Name: str, MovieID: str, MoviePrice: str, MovieDesc: str, MovieCategory: str, TicketStock: str) -> None:
        self._Name = Name
        self._MovieID = MovieID
        self._MoviePrice = MoviePrice
        self._MovieDesc = MovieDesc
        self._MovieCategory = MovieCategory
        self._TicketStock = TicketStock

    @property
    def Name(self) -> str:
        return self._Name

    @property
    def MovieID(self) -> str:
        return self._MovieID

    @property
    def MoviePrice(self) -> str:
        return self._MoviePrice

    @property
    def MovieDesc(self) -> str:
        return self._MovieDesc

    @property
    def MovieCategory(self) -> str:
        return self._MovieCategory

    @property
    def TicketStock(self) -> str:
        return self._TicketStock