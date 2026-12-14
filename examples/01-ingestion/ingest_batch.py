"""Exemple minimal d'ingestion batch des données synthétiques."""

from pathlib import Path
import csv


def ingest_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


if __name__ == "__main__":
    sample = Path(__file__).parents[2] / "data" / "raw" / "collecte.csv"
    print(f"{len(ingest_csv(sample))} lignes ingérées")
