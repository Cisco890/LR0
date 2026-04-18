"""Función CERRADURA(I) para ítems LR(0) (."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from lr0_item import LR0Item, item_key
from grammar import GrammarDict


@dataclass
class ClosureRound:
    """Una ronda del cálculo hasta punto fijo."""

    index: int
    lines: list[str] = field(default_factory=list)
    added: list[LR0Item] = field(default_factory=list)


@dataclass
class ClosureResult:
    """Conjunto final y traza por rondas."""

    items: frozenset[LR0Item]
    rounds: list[ClosureRound]


def closure(
    initial: Iterable[LR0Item],
    grammar: GrammarDict,
    nonterminals: set[str] | frozenset[str],
) -> ClosureResult:

    nt = frozenset(nonterminals)
    j: dict[tuple[str, tuple[str, ...], int], LR0Item] = {}
    for it in initial:
        j[item_key(it)] = it

    rounds: list[ClosureRound] = []
    round_idx = 0

    while True:
        round_idx += 1
        r = ClosureRound(index=round_idx)
        added_keys: set[tuple[str, tuple[str, ...], int]] = set()

        snapshot = sorted(j.values(), key=lambda x: (x.lhs, x.rhs, x.dot))
        for item in snapshot:
            if item.is_dot_at_end():
                r.lines.append(
                    f"Se analiza: {item}\n  -> El punto está al final; no se incorporan nuevas producciones."
                )
                continue

            sym = item.symbol_after_dot()
            assert sym is not None

            if sym not in nt:
                r.lines.append(
                    f"Se analiza: {item}\n  -> El punto está antes del terminal {sym!r}; no se expande."
                )
                continue

            prods = grammar.get(sym, [])
            if not prods:
                r.lines.append(
                    f"Se analiza: {item}\n  -> No hay producciones para el no terminal {sym!r}."
                )
                continue

            r.lines.append(
                f"Se analiza: {item}\n  -> El punto está antes del no terminal {sym!r}"
            )
            for gamma in prods:
                new_item = LR0Item.from_production(sym, gamma, 0)
                k = item_key(new_item)
                if k not in j and k not in added_keys:
                    j[k] = new_item
                    added_keys.add(k)
                    r.added.append(new_item)
                    r.lines.append(f"  Se agrega: {new_item}")

        if not r.added:
            r.lines.append("No se agregaron nuevos ítems en esta ronda (punto fijo).")
            rounds.append(r)
            break

        rounds.append(r)

    return ClosureResult(items=frozenset(j.values()), rounds=rounds)


def closure_only_items(
    initial: Iterable[LR0Item],
    grammar: GrammarDict,
    nonterminals: set[str] | frozenset[str],
) -> frozenset[LR0Item]:
    """Solo el conjunto final."""
    return closure(initial, grammar, nonterminals).items
