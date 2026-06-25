import sqlite3
from datetime import date
from pathlib import Path

from pydantic import BaseModel, Field


class MindestlohnRecord(BaseModel):
    gewerk: str
    regelung: str
    tarifvertrag: str | None = None
    lohngruppe: str
    betrag_euro_pro_stunde: float
    region: str = "bundesweit"
    gueltig_ab: str
    gueltig_bis: str | None = None
    ave_status: str | None = None
    ave_datum: str | None = None
    quelle_url: str
    erfasst_am: str
    erfasst_von: str


class MindestlohnLookupResult(BaseModel):
    found: bool
    records: list[MindestlohnRecord] = Field(default_factory=list)
    milog_betrag: float | None = None
    milog_gueltig_ab: str | None = None
    milog_quelle_url: str | None = None


class MindestlohnRepository:
    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self._ensure_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _ensure_schema(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS branchen_mindestlohn (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    gewerk TEXT NOT NULL,
                    regelung TEXT NOT NULL,
                    tarifvertrag TEXT,
                    lohngruppe TEXT NOT NULL,
                    betrag_euro_pro_stunde REAL NOT NULL,
                    region TEXT DEFAULT 'bundesweit',
                    gueltig_ab DATE NOT NULL,
                    gueltig_bis DATE,
                    ave_status TEXT,
                    ave_datum DATE,
                    quelle_url TEXT NOT NULL,
                    erfasst_am DATE NOT NULL,
                    erfasst_von TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS milog (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    betrag_euro_pro_stunde REAL NOT NULL,
                    gueltig_ab DATE NOT NULL,
                    gueltig_bis DATE,
                    quelle_url TEXT NOT NULL,
                    erfasst_am DATE NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_mindestlohn_gewerk
                    ON branchen_mindestlohn(gewerk);
                CREATE INDEX IF NOT EXISTS idx_mindestlohn_gueltig
                    ON branchen_mindestlohn(gueltig_ab, gueltig_bis);
            """)

    def get_mindestlohn(self, gewerk: str, stichtag: date | None = None) -> MindestlohnLookupResult:
        if stichtag is None:
            stichtag = date.today()
        stichtag_str = stichtag.isoformat()

        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM branchen_mindestlohn
                WHERE LOWER(gewerk) = LOWER(?)
                  AND gueltig_ab <= ?
                  AND (gueltig_bis IS NULL OR gueltig_bis >= ?)
                ORDER BY lohngruppe, region
                """,
                (gewerk, stichtag_str, stichtag_str),
            ).fetchall()

            records = [
                MindestlohnRecord(
                    gewerk=row["gewerk"],
                    regelung=row["regelung"],
                    tarifvertrag=row["tarifvertrag"],
                    lohngruppe=row["lohngruppe"],
                    betrag_euro_pro_stunde=row["betrag_euro_pro_stunde"],
                    region=row["region"],
                    gueltig_ab=row["gueltig_ab"],
                    gueltig_bis=row["gueltig_bis"],
                    ave_status=row["ave_status"],
                    ave_datum=row["ave_datum"],
                    quelle_url=row["quelle_url"],
                    erfasst_am=row["erfasst_am"],
                    erfasst_von=row["erfasst_von"],
                )
                for row in rows
            ]

            milog_row = conn.execute(
                """
                SELECT * FROM milog
                WHERE gueltig_ab <= ?
                  AND (gueltig_bis IS NULL OR gueltig_bis >= ?)
                ORDER BY gueltig_ab DESC
                LIMIT 1
                """,
                (stichtag_str, stichtag_str),
            ).fetchone()

            milog_betrag = None
            milog_gueltig_ab = None
            milog_quelle = None
            if milog_row:
                milog_betrag = milog_row["betrag_euro_pro_stunde"]
                milog_gueltig_ab = milog_row["gueltig_ab"]
                milog_quelle = milog_row["quelle_url"]

            return MindestlohnLookupResult(
                found=len(records) > 0,
                records=records,
                milog_betrag=milog_betrag,
                milog_gueltig_ab=milog_gueltig_ab,
                milog_quelle_url=milog_quelle,
            )

    def seed_from_csv(self, csv_path: str | Path) -> int:
        import csv

        inserted = 0
        with self._connect() as conn, open(csv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                if row.get("table") == "milog":
                    conn.execute(
                        """
                        INSERT INTO milog
                            (betrag_euro_pro_stunde, gueltig_ab, gueltig_bis, quelle_url, erfasst_am)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            float(row["betrag_euro_pro_stunde"]),
                            row["gueltig_ab"],
                            row.get("gueltig_bis") or None,
                            row["quelle_url"],
                            row["erfasst_am"],
                        ),
                    )
                else:
                    conn.execute(
                        """
                        INSERT INTO branchen_mindestlohn
                            (gewerk, regelung, tarifvertrag, lohngruppe, betrag_euro_pro_stunde,
                             region, gueltig_ab, gueltig_bis, ave_status, ave_datum,
                             quelle_url, erfasst_am, erfasst_von)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            row["gewerk"],
                            row["regelung"],
                            row.get("tarifvertrag") or None,
                            row["lohngruppe"],
                            float(row["betrag_euro_pro_stunde"]),
                            row.get("region", "bundesweit"),
                            row["gueltig_ab"],
                            row.get("gueltig_bis") or None,
                            row.get("ave_status") or None,
                            row.get("ave_datum") or None,
                            row["quelle_url"],
                            row["erfasst_am"],
                            row.get("erfasst_von", "seed"),
                        ),
                    )
                inserted += 1
        return inserted
