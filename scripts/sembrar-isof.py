#!/usr/bin/env python3
"""Siembra la serie completa de tokens ISO_f en el registro de eco.

Lee el FiatFRegistry desplegado en BSC testnet (la única fuente de
verdad de la serie fiduciaria) y genera el módulo de semillas
``src/ecocore/seeds/contracts/bsct_isof_seeds.py`` con todos los
tokens registrados (nombre corto, símbolo <ISO>_f y dirección).

Uso (con el venv de eco, que trae web3.py):

    ~/venvs-eco/bin/python scripts/sembrar-isof.py [--rpc URL]

Sin custodia: el script solo lee la cadena; no firma nada.
"""

import argparse
import json
import sys
from pathlib import Path

from web3 import Web3

REGISTRY = "0x0126353272182781154556b142bd5a34d933214a"
RPC_DEFECTO = "https://data-seed-prebsc-1-s1.binance.org:8545"

REGISTRY_ABI = json.loads(
    """[
      {"inputs":[],"name":"count","outputs":[{"name":"","type":"uint256"}],
       "stateMutability":"view","type":"function"},
      {"inputs":[{"name":"index_","type":"uint256"}],"name":"isoAt",
       "outputs":[{"name":"","type":"string"}],"stateMutability":"view","type":"function"},
      {"inputs":[{"name":"iso_","type":"string"}],"name":"entryOf",
       "outputs":[{"name":"token","type":"address"},{"name":"name","type":"string"},
                   {"name":"deprecated","type":"bool"}],
       "stateMutability":"view","type":"function"}
    ]"""
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpc", default=RPC_DEFECTO, help="RPC de BSC testnet")
    parser.add_argument(
        "--salida",
        default=str(
            Path(__file__).resolve().parent.parent
            / "src/ecocore/seeds/contracts/bsct_isof_seeds.py"
        ),
        help="Fichero de semillas a generar",
    )
    args = parser.parse_args()

    w3 = Web3(Web3.HTTPProvider(args.rpc, request_kwargs={"timeout": 30}))
    if not w3.is_connected():
        print(f"No se pudo conectar con el RPC {args.rpc}", file=sys.stderr)
        return 1
    if w3.eth.chain_id != 97:
        print(f"El RPC no es BSC testnet (chain {w3.eth.chain_id})", file=sys.stderr)
        return 1

    registry = w3.eth.contract(
        address=Web3.to_checksum_address(REGISTRY), abi=REGISTRY_ABI
    )
    n = registry.functions.count().call()
    print(f"FiatFRegistry {REGISTRY}: {n} ISO registrados")

    lineas = [
        '"""Semillas de la serie ISO_f completa en BSC testnet (bsct).',
        "",
        "GENERADO por scripts/sembrar-isof.py leyendo el FiatFRegistry",
        f"({REGISTRY}); no editar a mano: regenerar con el script.",
        '"""',
        "from ecocore.models.types import ContractFields",
        "",
    ]
    variables = []
    for i in range(n):
        iso = registry.functions.isoAt(i).call()
        token, nombre, deprecated = registry.functions.entryOf(iso).call()
        var = iso.lower().replace("-", "_") + "_f"
        variables.append(var)
        desc = f"{nombre} — {iso}_f (serie ISO_f)"
        if deprecated:
            desc += " — DEPRECADO"
        lineas += [
            f"{var}: ContractFields = {{",
            f'    "name": "{var}",',
            f'    "desc": "{desc}",',
            '    "type": "erc20",',
            f'    "address": "{token}",',
            '    "chain": "bsct",',
            "}",
            "",
        ]
    lineas.append(f"all = [{', '.join(variables)}]")
    lineas.append("")

    salida = Path(args.salida)
    salida.write_text("\n".join(lineas))
    print(f"Escrito {salida} con {n} tokens ISO_f")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
