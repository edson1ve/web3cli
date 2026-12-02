from ecocore.db import DB
from ecocore.helpers.database import init_db
from ecocore.helpers.seed import populate_db
from ecocore.models import MODELS


def main(populate: bool = True) -> None:
    """Create a new in-memory database and populate it with sample data"""
    init_db(DB, MODELS, ":memory:")
    if populate:
        populate_db()
