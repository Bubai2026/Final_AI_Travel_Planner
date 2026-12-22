"""Pure scoring functions (no model needed)."""
import re


def reciprocal_rank(names: list[str], relevant: str) -> float:
    return next((1 / i for i, n in enumerate(names, 1) if n == relevant), 0.0)


def tools_match(expected: dict, calls: list[dict]) -> bool:
    """Exactly the expected set of tools was used."""
    return set(expected) == {c["name"] for c in calls}


def args_match(expected: dict, calls: list[dict]) -> bool:
    """Every expected tool has a call with all the required argument values."""
    def same(a, b):
        return str(a).lower() == b.lower() if isinstance(b, str) else a == b

    return all(any(c["name"] == name and all(same(c["args"].get(k), v) for k, v in args.items())
                   for c in calls)
               for name, args in expected.items())


BOOKABLE = re.compile(r"\bSM\d+\b|Sample \w+ (?:Residency|Grand) \d\*")


def ungrounded(answer: str, tool_output: str) -> set[str]:
    """Flight codes or hotel names in the answer that no tool returned."""
    clean = answer.replace("\\*", "*")
    return set(BOOKABLE.findall(clean)) - set(BOOKABLE.findall(tool_output))
