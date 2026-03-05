import py_serializable

@py_serializable.serializable_class
class Politician:
    def __init__(self, *, Name: str, Address: str, Age: str, Position: str, Platform: str) -> None:
        self._Name = Name
        self._Address = Address
        self._Age = Age
        self._Position = Position
        self._Platform = Platform

    @property
    def Name(self) -> str:
        return self._Name

    @property
    def Address(self) -> str:
        return self._Address

    @property
    def Age(self) -> str:
        return self._Age

    @property
    def Position(self) -> str:
        return self._Position

    @property
    def Platform(self) -> str:
        return self._Platform