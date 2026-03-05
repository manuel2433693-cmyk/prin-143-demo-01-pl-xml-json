import py_serializable


@py_serializable.serializable_class
class RecordManagement:
    def __init__(self, *, studentID: str, name: str, course: str, yearLevel: str, email: str, status: str) -> None:
        self._studentID = studentID
        self._name = name
        self._course = course
        self._yearLevel = yearLevel
        self._email = email
        self._status = status

    @property
    def studentID(self) -> str:
        return self._studentID

    @property
    def name(self) -> str:
        return self._name

    @property
    def course(self) -> str:
        return self._course

    @property
    def yearLevel(self) -> str:
        return self._yearLevel

    @property
    def email(self) -> str:
        return self._email

    @property
    def status(self) -> str:
        return self._status