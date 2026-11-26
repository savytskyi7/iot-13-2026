"""Модуль для моделювання атомів і молекул та обчислення їх маси."""

from enum import Enum
from typing import List, Optional


def _validate_non_empty_str(value: str, field_name: str) -> str:
    """Перевіряє, що значення є непорожнім рядком, і обрізає пробіли."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} має бути непорожнім рядком.")
    return value.strip()


def _validate_non_negative_int(value: int, field_name: str) -> int:
    """Перевіряє, що значення є невід'ємним цілим числом."""
    if (
        isinstance(value, bool)
        or not isinstance(value, int)
        or value < 0
    ):
        raise ValueError(
            f"{field_name} має бути невід'ємним цілим числом."
        )
    return value


class AtomType(Enum):
    """Перелік можливих типів атома."""

    ISOTOPE = "ISOTOPE"
    RADIOACTIVE = "RADIOACTIVE"
    ION = "ION"
    ANTIMATTER = "ANTIMATTER"
    STABLE = "STABLE"


class Atom:
    """Клас, що описує окремий атом."""

    def __init__(
        self,
        name: str = "Unknown",
        atomic_mass_unit: float = 0.0,
        neutrons_number: int = 0,
        protons_number: int = 0,
        electrons_number: int = 0,
        atom_type: AtomType = AtomType.STABLE,
    ) -> None:
        """Ініціалізує атом із валідацією всіх характеристик."""
        self.name = name
        self.atomic_mass_unit = atomic_mass_unit
        self.neutrons_number = neutrons_number
        self.protons_number = protons_number
        self.electrons_number = electrons_number
        self.atom_type = atom_type

    @property
    def name(self) -> str:
        """Повертає назву атома."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = _validate_non_empty_str(value, "Назва атома")

    @property
    def atomic_mass_unit(self) -> float:
        """Повертає атомну масу в а.о.м."""
        return self._atomic_mass_unit

    @atomic_mass_unit.setter
    def atomic_mass_unit(self, mass: float) -> None:
        if (
            isinstance(mass, bool)
            or not isinstance(mass, (int, float))
            or mass < 0
        ):
            raise ValueError("Атомна маса має бути невід'ємним числом.")
        self._atomic_mass_unit = float(mass)

    @property
    def neutrons_number(self) -> int:
        """Повертає кількість нейтронів."""
        return self._neutrons_number

    @neutrons_number.setter
    def neutrons_number(self, neutrons: int) -> None:
        self._neutrons_number = _validate_non_negative_int(
            neutrons,
            "Кількість нейтронів",
        )

    @property
    def protons_number(self) -> int:
        """Повертає кількість протонів."""
        return self._protons_number

    @protons_number.setter
    def protons_number(self, protons: int) -> None:
        self._protons_number = _validate_non_negative_int(
            protons,
            "Кількість протонів",
        )

    @property
    def electrons_number(self) -> int:
        """Повертає кількість електронів."""
        return self._electrons_number

    @electrons_number.setter
    def electrons_number(self, electrons: int) -> None:
        self._electrons_number = _validate_non_negative_int(
            electrons,
            "Кількість електронів",
        )

    @property
    def atom_type(self) -> AtomType:
        """Повертає тип атома."""
        return self._atom_type

    @atom_type.setter
    def atom_type(self, value: AtomType) -> None:
        if not isinstance(value, AtomType):
            raise TypeError(
                "Тип атома має бути екземпляром переліку AtomType."
            )
        self._atom_type = value

    def is_neutral(self) -> bool:
        """Перевіряє, чи рівна кількість протонів та електронів."""
        return self._protons_number == self._electrons_number

    def __str__(self) -> str:
        """Повертає форматований рядок з інформацією про атом."""
        return (
            f"Атом: {self._name:<10} | "
            f"Маса: {self._atomic_mass_unit:<7.3f} а.о.м. | "
            f"p+: {self._protons_number:<2}, "
            f"n0: {self._neutrons_number:<2}, "
            f"e-: {self._electrons_number:<2} | "
            f"Тип: {self._atom_type.value:<11} | "
            f"is_neutral: {self.is_neutral()}"
        )

    def display_info(self) -> None:
        """Виводить інформацію про атом у консоль."""
        print(self)


class Molecule:
    """Клас, що описує молекулу як набір атомів."""

    def __init__(
        self,
        name: str = "Unknown Molecule",
        atoms: Optional[List[Atom]] = None,
    ) -> None:
        """Ініціалізує молекулу з назвою та списком атомів."""
        self.name = name
        self.atoms = atoms if atoms is not None else []

    @property
    def name(self) -> str:
        """Повертає назву молекули."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = _validate_non_empty_str(value, "Назва молекули")

    @property
    def atoms(self) -> List[Atom]:
        """Повертає копію списку атомів молекули."""
        return self._atoms.copy()

    @atoms.setter
    def atoms(self, atoms: List[Atom]) -> None:
        if (
            not isinstance(atoms, list)
            or not all(isinstance(atom, Atom) for atom in atoms)
        ):
            raise TypeError(
                "Очікується список об'єктів класу Atom."
            )
        self._atoms = list(atoms)

    def add_atom(self, atom: Atom) -> None:
        """Додає один атом до молекули."""
        if not isinstance(atom, Atom):
            raise TypeError("Додати можна лише об'єкт класу Atom.")
        self._atoms.append(atom)

    def sort_atoms_by_mass(self, descending: bool = False) -> None:
        """Сортує атоми молекули за атомною масою."""
        self._atoms.sort(
            key=lambda atom: atom.atomic_mass_unit,
            reverse=descending,
        )

    def __str__(self) -> str:
        """Повертає форматовану інформацію про молекулу та її атоми."""
        header = (
            f"=== Молекула: {self._name} "
            f"(Кількість атомів: {len(self._atoms)}) ==="
        )
        if not self._atoms:
            return f"{header}\nМолекула не містить атомів."
        atoms_info = "\n".join(str(atom) for atom in self._atoms)
        return f"{header}\n{atoms_info}"

    def display_info(self) -> None:
        """Виводить інформацію про молекулу в консоль."""
        print(self)


def find_average_mass(atoms: List[Atom]) -> float:
    """Обчислює середню атомну масу переданого списку атомів."""
    if not isinstance(atoms, list):
        raise TypeError("Очікується список об'єктів класу Atom.")
    if not atoms:
        return 0.0
    if not all(isinstance(atom, Atom) for atom in atoms):
        raise TypeError("Усі елементи списку мають бути об'єктами Atom.")
    total_mass = sum(atom.atomic_mass_unit for atom in atoms)
    return total_mass / len(atoms)


def main() -> None:
    """Демонструє роботу класів Atom, Molecule та find_average_mass."""
    h1 = Atom(
        name="Hydrogen-1",
        atomic_mass_unit=1.008,
        neutrons_number=0,
        protons_number=1,
        electrons_number=1,
        atom_type=AtomType.STABLE,
    )
    h2 = Atom(
        name="Deuterium",
        atomic_mass_unit=2.014,
        neutrons_number=1,
        protons_number=1,
        electrons_number=1,
        atom_type=AtomType.ISOTOPE,
    )
    c12 = Atom(
        name="Carbon-12",
        atomic_mass_unit=12.000,
        neutrons_number=6,
        protons_number=6,
        electrons_number=6,
        atom_type=AtomType.STABLE,
    )
    c14 = Atom(
        name="Carbon-14",
        atomic_mass_unit=14.003,
        neutrons_number=8,
        protons_number=6,
        electrons_number=6,
        atom_type=AtomType.RADIOACTIVE,
    )
    o16_ion = Atom(
        name="Oxygen-16",
        atomic_mass_unit=15.999,
        neutrons_number=8,
        protons_number=8,
        electrons_number=10,
        atom_type=AtomType.ION,
    )

    molecule = Molecule(
        name="Експериментальна сполука",
        atoms=[c14, h1, o16_ion, c12],
    )
    molecule.add_atom(h2)

    print("--- До сортування ---")
    molecule.display_info()

    molecule.sort_atoms_by_mass()
    print("\n--- Після сортування за масою (за зростанням) ---")
    molecule.display_info()

    avg_mass = find_average_mass(molecule.atoms)
    print(f"\nСередня маса атомів у молекулі: {avg_mass:.3f} а.о.м.")

    print("\n--- Перевірка властивостей та is_neutral() ---")
    print(
        f"Початковий стан {o16_ion.name}: "
        f"протонів = {o16_ion.protons_number}, "
        f"електронів = {o16_ion.electrons_number}, "
        f"is_neutral = {o16_ion.is_neutral()}"
    )
    o16_ion.electrons_number = 8
    o16_ion.atom_type = AtomType.STABLE
    print(
        f"Після зміни {o16_ion.name}: "
        f"протонів = {o16_ion.protons_number}, "
        f"електронів = {o16_ion.electrons_number}, "
        f"is_neutral = {o16_ion.is_neutral()}"
    )


if __name__ == "__main__":
    main()
