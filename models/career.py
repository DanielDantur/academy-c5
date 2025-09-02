from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .subject import Subject
    from .student import Student

class Career:
    def __init__(self, name:str, code:str) -> None:
        self.__name = name # internamente se llama _Career__name
        self.__code = code
        self.__subjects:list[Subject] = []
        self.students:list[Student] = []

    @property
    def name(self) -> str:
        # Acá puedo formatear la salida como quiera
        return self.__name
    
    @name.setter
    def name(self, new_name:str) -> None:
        # Acá puedo implementar validación
        if not new_name.replace(' ', '').isalpha():
            raise ValueError('Sólo se aceptan caracteres alfabéticos')
        self.__name = new_name.strip()

    @property
    def code(self) -> str:
        return self.__code
    
    @code.setter
    def code(self, new_code:str) -> None:
        if not new_code.replace(' ', '').isalnum():
            raise ValueError('Sólo se aceptan caracteres alfanuméricos')
        self.__code = new_code.strip()

    @property
    def subjects(self) -> list['Subject']:
        return sorted(self.__subjects, key=lambda subject: subject.name)

    def add_subject(self, new_subject:'Subject') -> None:
        self.__subjects.append(new_subject)