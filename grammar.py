"""Gramáticas LR(0) y aumento con símbolo inicial prima."""

from __future__ import annotations

from typing import FrozenSet

# Producción vacía: lista vacía (no usar símbolo 'ε' en la RHS internamente).
GrammarDict = dict[str, list[list[str]]]


def nonterminals_of(grammar: GrammarDict) -> FrozenSet[str]:
    """Conjunto de no terminales."""
    return frozenset(grammar.keys())


def augment(
    grammar: GrammarDict,
    old_start: str,
    prime_name: str,
) -> GrammarDict:

    if prime_name in grammar:
        raise ValueError(f"El símbolo {prime_name!r} ya existe en la gramática.")
    if old_start not in grammar:
        raise ValueError(f"Símbolo inicial {old_start!r} no está en la gramática.")
    new_g: GrammarDict = {prime_name: [[old_start]]}
    for k, v in grammar.items():
        new_g[k] = [list(p) for p in v]
    return new_g


# --- Gramáticas del enunciado  ---

def grammar_1() -> GrammarDict:
    """S -> S S + | S S * | a"""
    return {
        "S": [
            ["S", "S", "+"],
            ["S", "S", "*"],
            ["a"],
        ],
    }


def grammar_2() -> GrammarDict:
    """S -> ( S ) | ε"""
    return {
        "S": [
            ["(", "S", ")"],
            [],  # ε
        ],
    }


def grammar_3() -> GrammarDict:
    """S -> L ; L -> a L | a"""
    return {
        "S": [["L"]],
        "L": [
            ["a", "L"],
            ["a"],
        ],
    }


def grammar_4() -> GrammarDict:
    """Gramática aritmética clásica."""
    return {
        "E": [
            ["E", "+", "T"],
            ["T"],
        ],
        "T": [
            ["T", "*", "F"],
            ["F"],
        ],
        "F": [
            ["(", "E", ")"],
            ["id"],
        ],
    }


def all_named_grammars() -> dict[str, tuple[GrammarDict, str, str]]:

    return {
        "Gramática 1": (grammar_1(), "S", "S'"),
        "Gramática 2": (grammar_2(), "S", "S'"),
        "Gramática 3": (grammar_3(), "S", "S'"),
        "Gramática 4": (grammar_4(), "E", "E'"),
    }
