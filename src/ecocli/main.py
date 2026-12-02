import configparser
import os
from typing import Callable

import peewee
from cement import init_defaults
from cement.core.exc import CaughtSignal
from web3.exceptions import Web3Exception

from ecocli import hooks
from ecocli.controllers.abi_controller import AbiController
from ecocli.controllers.base_controller import BaseController
from ecocli.controllers.call_controller import CallController
from ecocli.controllers.config_controller import ConfigController
from ecocli.controllers.crud.address_controller import AddressController
from ecocli.controllers.crud.chain_controller import ChainController
from ecocli.controllers.crud.contract_controller import ContractController
from ecocli.controllers.crud.history_controller import HistoryController
from ecocli.controllers.crud.rpc_controller import RpcController
from ecocli.controllers.db_controller import DbController
from ecocli.controllers.misc_controller import MiscController
from ecocli.controllers.replay_controller import ReplayController
from ecocli.controllers.send_controller import SendController
from ecocli.controllers.subscribe_controller import SubscribeController
from ecocli.controllers.token_controller import TokenController
from ecocli.controllers.transact_controller import TransactController
from ecocli.controllers.tx_controller import TxController
from ecocli.exceptions import EcoError
from ecocli.framework.app import App
from ecocli.helpers.args import override_arg
from ecocore.db import DB
from ecocore.exceptions import EcoCoreError
from ecocore.models import MODELS

# Configuration defaults
CONFIG = init_defaults("eco")
CONFIG["eco"] = {
    "debug": False,
    "default_chain": "bsct",
    "default_priority_fee": 0.0001,
    "db_file": os.path.join(
        os.path.expanduser("~"), ".eco", "database", "eco.sqlite"
    ),
    "populate_db": True,
    "output_table_format": "fancy_grid",
    "output_table_wrap": 33,
    "post_callback_timeout": 15,
}


class Eco(App):
    """Eco primary application."""

    class Meta:
        label = "eco"

        # configuration defaults
        config_defaults = CONFIG

        # call sys.exit() on close
        exit_on_close = True

        # load additional framework extensions
        extensions = [
            "yaml",
            "json",
            "colorlog",
            "jinja2",
            "ecocli.framework.ext_print",
            "tabulate",
        ]

        # configuration handler
        config_handler = "yaml"

        # Path of configuration file(s).
        # The order is important as the later files override
        # the settings in the previous ones.
        config_files = [
            os.path.join(os.path.expanduser("~"), ".eco", "config", "eco.yml"),
            os.path.join(os.getcwd(), "eco.yml"),
        ]

        # configuration file suffix
        config_file_suffix = ".yml"

        # set the log handler
        log_handler = "colorlog"

        # set the output handler
        output_handler = "yaml"

        # register handlers
        handlers = [
            BaseController,
            ConfigController,
            DbController,
            ChainController,
            RpcController,
            AddressController,
            HistoryController,
            ContractController,
            MiscController,
            SendController,
            TxController,
            AbiController,
            CallController,
            TransactController,
            TokenController,
            ReplayController,
            SubscribeController,
        ]

        # database object & models
        db_instance = DB
        db_models = MODELS

        # extend the app with cement hook system
        hooks = [
            ("post_setup", hooks.post_setup),
            ("post_argument_parsing", hooks.post_argument_parsing),
        ]


def main(filter_app: Callable[[App], App] = None) -> None:
    with Eco() as app:
        try:
            if filter_app:
                app = filter_app(app)
            app.run()

        except AssertionError as e:
            print("AssertionError > %s" % e)
            app.exit_code = 1

            if app.debug is True:
                import traceback

                traceback.print_exc()

        except (
            EcoError,
            EcoCoreError,
            configparser.NoOptionError,
            NotImplementedError,
            peewee.PeeweeException,
        ) as e:
            print("EcoError > %s" % e)
            app.exit_code = 1

            if app.debug is True:
                import traceback

                traceback.print_exc()

        except Web3Exception as e:
            print("web3.py error > %s" % e)
            app.exit_code = 1

            if app.debug is True:
                import traceback

                traceback.print_exc()

        except CaughtSignal as e:
            # Default Cement signals are SIGINT and SIGTERM, exit 0 (non-error)
            print("\n%s" % e)
            app.exit_code = 0


if __name__ == "__main__":
    main()


def ecot() -> None:
    """Atajo: usa la cadena por defecto del ecosistema (BSC testnet, 97)"""
    main(lambda a: override_arg(a, "chain", "bsct"))


def ecob() -> None:
    """Atajo: usa BSC mainnet (56)"""
    main(lambda a: override_arg(a, "chain", "bnb"))
