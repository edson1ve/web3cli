from cement import fs

from tests.ecocli.main import CONFIG, Web3CliTest
from ecocore.models.chain import Chain
from ecocore.models.contract import Contract


def test_db_creation() -> None:
    """DB should be created after setup, no need to run the app."""
    with Web3CliTest() as app:
        assert app.db.database == CONFIG["ecocli"]["db_file"]


def test_db_creation_with_custom_db_path(tmp: fs.Tmp) -> None:
    CONFIG["ecocli"]["db_file"] = f"{tmp.dir}/ecocli.sqlite"
    with Web3CliTest() as app:
        assert app.db.database == f"{tmp.dir}/ecocli.sqlite"


def test_db_is_populated() -> None:
    """When populate_db is True, DB should contain some chains
    and contracts after setup"""
    CONFIG["ecocli"]["populate_db"] = True
    with Web3CliTest() as app:
        assert len(Chain.get_all()) > 0
        assert len(Contract.get_all()) > 0


def test_db_is_not_populated() -> None:
    """When populate_db is False, DB should not contain any chains
    or contracts after setup"""
    CONFIG["ecocli"]["populate_db"] = False
    with Web3CliTest() as app:
        assert len(Chain.get_all()) == 0
        assert len(Contract.get_all()) == 0
