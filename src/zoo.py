"""Класс Zoo, демонстрирующий композицию и управление коллекцией."""

from typing import List, Optional
from src.animal import Animal


class Zoo:
    """
    Класс Zoo, управляющий коллекцией животных.
    
    Этот класс демонстрирует:
    - Композицию (отношение "имеет")
    - Управление коллекцией
    - Принцип единственности ответственности
    """

    def __init__(self, name: str, location: str) -> None:
        """
        Инициализация зоопарка.
        
        Аргументы:
            name: Название зоопарка
            location: Локация зоопарка
        """
        self._name = name
        self._location = location
        self._animals: List[Animal] = []

    @property
    def name(self) -> str:
        """Получить название зоопарка."""
        return self._name

    @property
    def location(self) -> str:
        """Получить локацию зоопарка."""
        return self._location

    @property
    def animals(self) -> List[Animal]:
        """Получить всех животных в зоопарке."""
        return self._animals.copy()

    def add_animal(self, animal: Animal) -> None:
        """
        Добавить животное в зоопарк.
        
        Аргументы:
            animal: Животное для добавления
        """
        self._animals.append(animal)
        print(f"{animal} был добавлен в {self._name}!")

    def remove_animal(self, animal: Animal) -> bool:
        """
        Удалить животное из зоопарка.
        
        Аргументы:
            animal: Животное для удаления
            
        Возвращает:
            True если суммонт был делетед, False иф не найден
        """
        if animal in self._animals:
            self._animals.remove(animal)
            print(f"{animal} был удален из {self._name}.")
            return True
        return False

    def find_animal_by_name(self, name: str) -> Optional[Animal]:
        """
        Найти животное по основанию имени.
        
        Аргументы:
            name: Наименование для поиска
            
        Возвращает:
            Животное если найдено, None еэже
        """
        for animal in self._animals:
            if animal.name.lower() == name.lower():
                return animal
        return None

    def get_all_sounds(self) -> List[str]:
        """
        Получить звуки со всех еН в почти.
        
        Возвращает:
            Нифр ђко-у сделан всеми животными
        """
        return [animal.make_sound() for animal in self._animals]

    def feed_all(self) -> None:
        """Накормить всех животных в зоопарке."""
        print(f"\n--- Время кормления в {self._name} ---")
        for animal in self._animals:
            animal.eat("zoo food")

    def exercise_all(self, minutes: int) -> None:
        """
        Физическая нагружую для всех дейстательных.
        
        Аргументы:
            minutes: Время фидуркеčий (минут)
        """
        print(f"\n--- Время втрания в {self._name} ({minutes} минут) ---")
        for animal in self._animals:
            animal.exercise(minutes)

    def get_animal_count(self) -> int:
        """Получить количество животных в зоопарке."""
        return len(self._animals)

    def get_species_count(self, species: str) -> int:
        """
        Посетность животных определенного вида.
        
        Аргументы:
            species: Вид до насчета
            
        Возвращает:
            Количество животных эта вида
        """
        return sum(1 for animal in self._animals if animal.species.lower() == species.lower())

    def display_animals(self) -> None:
        """Отобразить информацию о всех животных в зоопарке."""
        if not self._animals:
            print(f"Зоопарк {self._name} еще не имеет животных.")
            return

        print(f"\n--- Животные в {self._name} ({self.get_animal_count()}) ---")
        for i, animal in enumerate(self._animals, 1):
            print(f"{i}. {animal.get_info()}")

    def __str__(self) -> str:
        """Вернуть строковое представление зоопарка."""
        return f"{self._name} парк \u0432 {self._location} ({self.get_animal_count()} животных)"

    def __repr__(self) -> str:
        """Вернуть детальное строковое представление."""
        return f"Zoo(name='{self._name}', location='{self._location}', animals={self.get_animal_count()})"
