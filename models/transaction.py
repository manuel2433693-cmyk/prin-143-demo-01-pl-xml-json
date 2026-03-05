import py_serializable

@py_serializable.serializable_class
class Transaction:
    def __init__(self, *, transactionID: str, accountNumber: str, date: str, transactionType: str, amount: str, remainingBalance: str) -> None:
        self._transactionID = transactionID
        self._accountNumber = accountNumber
        self._date = date
        self._transactionType = transactionType
        self._amount = amount
        self._remainingBalance = remainingBalance

    @property
    def transactionID(self) -> str:
        return self._transactionID

    @property
    def accountNumber(self) -> str:
        return self._accountNumber

    @property
    def date(self) -> str:
        return self._date

    @property
    def transactionType(self) -> str:
        return self._transactionType

    @property
    def amount(self) -> str:
        return self._amount

    @property
    def remainingBalance(self) -> str:
        return self._remainingBalance