"""
Demostración de CERRADURA para ítems LR(0) sobre las gramáticas del enunciado.
"""

from __future__ import annotations

from grammar import GrammarDict, all_named_grammars, augment, nonterminals_of
from lr0_item import LR0Item
from closure import closure


def print_closure_demo(
    title: str,
    grammar: GrammarDict,
    initial_items: list[LR0Item],
    label: str,
) -> None:
    nts = nonterminals_of(grammar)
    print("=" * 72)
    print(title)
    print(label)
    print("Conjunto inicial:")
    for it in initial_items:
        print(f"  {it}")
    print()

    result = closure(initial_items, grammar, nts)

    for rnd in result.rounds:
        print(f"Ronda {rnd.index}:")
        for line in rnd.lines:
            for sub in line.split("\n"):
                print(f"  {sub}")
        print()

    print("Cerradura completa:")
    for it in sorted(
        result.items,
        key=lambda x: (x.lhs, x.rhs, x.dot),
    ):
        print(f"  {it}")
    print()


def main() -> None:
    named = all_named_grammars()

    # --- Gramática 1: S -> S S + | S S * | a ---
    g1, s1, p1 = named["Gramática 1"]
    ag1 = augment(g1, s1, p1)
    print_closure_demo(
        "Gramática 1 (aumentada)",
        ag1,
        [LR0Item.from_production(p1, [s1], 0)],
        "Prueba tipo A: ítem con punto al inicio del cuerpo del axioma aumentado.",
    )
    print_closure_demo(
        "Gramática 1 (aumentada)",
        ag1,
        [LR0Item.from_production("S", ["S", "S", "+"], 1)],
        "Prueba tipo B: punto antes de un no terminal interno (S -> S . S +).",
    )
    print_closure_demo(
        "Gramática 1 (aumentada)",
        ag1,
        [LR0Item.from_production("S", ["a"], 1)],
        "Prueba tipo C: punto al final (S -> a .); la cerradura no crece.",
    )

    # --- Gramática 2: S -> ( S ) | ε ---
    g2, s2, p2 = named["Gramática 2"]
    ag2 = augment(g2, s2, p2)
    print_closure_demo(
        "Gramática 2 (aumentada)",
        ag2,
        [LR0Item.from_production(p2, [s2], 0)],
        "Prueba tipo A: S' -> . S",
    )
    print_closure_demo(
        "Gramática 2 (aumentada)",
        ag2,
        [LR0Item.from_production("S", ["(", "S", ")"], 1)],
        "Prueba tipo B: S -> ( . S )",
    )
    print_closure_demo(
        "Gramática 2 (aumentada)",
        ag2,
        [LR0Item.from_production("S", ["(", "S", ")"], 3)],
        "Prueba tipo C: S -> ( S ) .",
    )
    print_closure_demo(
        "Gramatica 2 (aumentada) - produccion epsilon",
        ag2,
        [LR0Item.from_production("S", [], 0)],
        "Item unico para epsilon (RHS vacia): S -> . ; el punto ya esta al final logico.",
    )

    # --- Gramática 3: S -> L ; L -> a L | a ---
    g3, s3, p3 = named["Gramática 3"]
    ag3 = augment(g3, s3, p3)
    print_closure_demo(
        "Gramática 3 (aumentada)",
        ag3,
        [LR0Item.from_production(p3, [s3], 0)],
        "Prueba tipo A: S' -> . S",
    )
    print_closure_demo(
        "Gramática 3 (aumentada)",
        ag3,
        [LR0Item.from_production("L", ["a", "L"], 1)],
        "Prueba tipo B: L -> a . L",
    )
    print_closure_demo(
        "Gramática 3 (aumentada)",
        ag3,
        [LR0Item.from_production("L", ["a"], 1)],
        "Prueba tipo C: L -> a .",
    )

    # --- Gramática 4: aritmética ---
    g4, s4, p4 = named["Gramática 4"]
    ag4 = augment(g4, s4, p4)
    print_closure_demo(
        "Gramática 4 (aumentada)",
        ag4,
        [LR0Item.from_production(p4, [s4], 0)],
        "Prueba tipo A: E' -> . E",
    )
    print_closure_demo(
        "Gramática 4 (aumentada)",
        ag4,
        [LR0Item.from_production("E", ["E", "+", "T"], 2)],
        "Prueba tipo B: E -> E + . T",
    )
    print_closure_demo(
        "Gramática 4 (aumentada)",
        ag4,
        [LR0Item.from_production("T", ["T", "*", "F"], 2)],
        "Prueba tipo B: T -> T * . F",
    )
    print_closure_demo(
        "Gramática 4 (aumentada)",
        ag4,
        [LR0Item.from_production("F", ["id"], 1)],
        "Prueba tipo C: F -> id .",
    )


if __name__ == "__main__":
    main()
