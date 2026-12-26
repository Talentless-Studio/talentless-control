"""Compare a control reference with a record key, using only invented data."""

from dataclasses import dataclass

from demo import changes


@dataclass(frozen=True)
class Row:
    ref: int
    record: str | None
    label: str

    def line(self) -> str:
        return f'#{self.ref} button "{self.label}"'


def compare(before: list[Row], after: list[Row]) -> list[str]:
    """Classify records in the same window. Request a new baseline if keys are ambiguous."""
    for rows in (before, after):
        records = {row.record for row in rows if row.record}
        refs = {row.ref for row in rows}
        if len(records) != len(rows) or len(refs) != len(rows):
            return ["Read the full list again"]

    # Match by identity first. A control may move and change its label in one update.
    old = {row.record: row for row in before}
    out = []
    for row in after:
        previous = old.pop(row.record, None)
        if previous is None:
            out.append(f"Added at #{row.ref}")
            continue
        if row.ref != previous.ref:
            out.append(f"Moved #{previous.ref} to #{row.ref}")
        if row.label != previous.label:
            out.append(f"Renamed at #{row.ref}")
    out.extend(f"Removed from #{row.ref}" for row in old.values())
    return out or ["No change"]


def main() -> None:
    before = [Row(1, "a", "Inbox"), Row(2, "b", "Draft")]
    renamed = [before[0], Row(2, "b", "Review")]
    replaced = [before[0], Row(2, "c", "Review")]
    for case, after in (("Rename", renamed), ("Replacement", replaced)):
        plain = changes([r.line() for r in before], [r.line() for r in after])
        print(case)
        print("  Text   ", *plain)
        print("  Keyed  ", ", ".join(compare(before, after)))


if __name__ == "__main__":
    main()
