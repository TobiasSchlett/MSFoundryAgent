import os
from pathlib import Path

import pytest

from nu_compliance.tools.mindestlohn_db import MindestlohnRepository


@pytest.fixture
def tmp_db(tmp_path: Path) -> MindestlohnRepository:
    db_path = tmp_path / "test_mindestlohn.db"
    repo = MindestlohnRepository(db_path)
    return repo


@pytest.fixture
def seeded_db(tmp_db: MindestlohnRepository) -> MindestlohnRepository:
    seed_csv = Path(__file__).parent.parent / "data" / "seed_mindestlohn.csv"
    if seed_csv.exists():
        tmp_db.seed_from_csv(seed_csv)
    return tmp_db
