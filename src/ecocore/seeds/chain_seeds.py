from typing import List

from ecocore.models.types import ChainFields

# Cadenas del ecosistema GOLDT. La cadena por defecto es BSC
# testnet (bsct, 97), donde vive hoy toda la flota de contratos;
# BSC mainnet (bnb, 56) queda disponible y seleccionable con
# --chain bnb o el atajo ecob. Anvil se conserva para desarrollo
# local.

bsct: ChainFields = {
    "name": "bsct",
    "desc": "BNB Smart Chain Testnet (ecosistema GOLDT)",
    "chain_id": 97,
    "coin": "tBNB",
    "tx_type": 1,
    "middlewares": "geth_poa_middleware",
    "rpcs": [
        {
            "url": "https://data-seed-prebsc-1-s1.binance.org:8545",
        },
        {
            "url": "https://bsc-testnet-rpc.publicnode.com",
        },
    ],
}

bnb: ChainFields = {
    "name": "bnb",
    "desc": "BNB Smart Chain Mainnet",
    "chain_id": 56,
    "coin": "BNB",
    "tx_type": 1,
    "middlewares": "geth_poa_middleware",
    "rpcs": [
        {
            "url": "https://bsc-dataseed.binance.org/",
        },
        {
            "url": "https://bsc-dataseed1.binance.org/",
        },
    ],
}

anvil: ChainFields = {
    "name": "anvil",
    "desc": "Anvil local chain",
    "chain_id": 31337,
    "coin": "ETH",
    "tx_type": 2,
    "middlewares": "",
    "rpcs": [
        {
            "url": "http://127.0.0.1:8545",
        }
    ],
}

all: List[ChainFields] = [
    bsct,
    bnb,
    anvil,
]
