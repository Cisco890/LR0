"""Representación de ítems LR(0)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class LR0Item:

    lhs: str
    rhs: tuple[str, ...]
    dot: int

    def __post_init__(self) -> None:
        if self.dot < 0 or self.dot > len(self.rhs):
            raise ValueError(f"dot fuera de rango: {self.dot} para rhs de longitud {len(self.rhs)}")

    def symbol_after_dot(self) -> Optional[str]:
        if self.dot >= len(self.rhs):
            return None
        return self.rhs[self.dot]

    def is_dot_at_end(self) -> bool:
        """True si el punto está al final (incluye producción vacía ε con un solo ítem)."""
        return self.dot >= len(self.rhs)

    def __str__(self) -> str:
        return self.to_string()

    def to_string(self) -> str:
        """Formato legible tipo Libro del Dragón, p. ej. E -> E + . T o S -> ."""
        if not self.rhs:
            # Producción ε: un solo ítem con punto "al inicio" que coincide con estar listo para reducir.
            return f"{self.lhs} -> ."

        left = list(self.rhs[: self.dot])
        right = list(self.rhs[self.dot :])
        parts: list[str] = []
        if left:
            parts.append(" ".join(left))
        parts.append(".")
        if right:
            parts.append(" ".join(right))
        return f"{self.lhs} -> {' '.join(parts)}"

    @classmethod
    def from_production(cls, lhs: str, rhs: list[str], dot: int = 0) -> "LR0Item":
        """Construye un ítem a partir de una producción con el punto en `dot`."""
        return cls(lhs=lhs, rhs=tuple(rhs), dot=dot)


def item_key(item: LR0Item) -> tuple[str, tuple[str, ...], int]:
    """Clave estable para conjuntos / comparación explícita."""
    return (item.lhs, item.rhs, item.dot)
