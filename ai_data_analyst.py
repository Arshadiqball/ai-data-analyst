"""Answer max, min, and average from a small table."""
from __future__ import annotations

class Table:
    def __init__(self, columns: list[str], rows: list[list[str]]) -> None:
        if not columns or any(len(row) != len(columns) for row in rows):
            raise ValueError("rectangular table required")
        self.columns = columns
        self.rows = rows
    def ask(self, question: str) -> float:
        parts = question.lower().split()
        if len(parts) != 2 or parts[0] not in {"max", "min", "average"} or parts[1] not in self.columns:
            raise ValueError("ask max, min, or average of a known column")
        index = self.columns.index(parts[1])
        values = [float(row[index]) for row in self.rows]
        if not values:
            raise ValueError("no rows")
        if parts[0] == "max":
            return max(values)
        if parts[0] == "min":
            return min(values)
        return sum(values) / len(values)

def main() -> None:
    print(Table(["amount"], [["2"], ["4"]]).ask("average amount"))

if __name__ == "__main__":
    main()
