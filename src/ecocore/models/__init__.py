from typing import List, Type

from peewee import Model

from ecocore.models.address import Address
from ecocore.models.chain import Chain, ChainRpc, Rpc
from ecocore.models.contract import Contract, ContractType
from ecocore.models.signer import Signer
from ecocore.models.tx import Tx

MODELS: List[Type[Model]] = [
    Signer,
    Address,
    Chain,
    Rpc,
    ChainRpc,
    Tx,
    ContractType,
    Contract,
]
