# eco — el CLI nativo del ecosistema GOLDT

Interactúa con BSC y con los contratos del ecosistema GOLDT desde la
terminal: saldos, bloques, transacciones, lecturas y escrituras de
contratos, sin escribir código y sin depender de frontends de terceros.

`eco` es la versión nativa para GOLDT de [web3cli](https://github.com/coccoinomane/web3cli)
de coccoinomane (licencia MIT, véase `LICENSE` y `NOTICE`): misma base,
podada y reorientada a la casa. Es el hermano de terminal de
[ecosdk](https://github.com/edson1ve/python-sdk), con el que comparte
cadenas por defecto y convención de custodia.

## Qué cambia respecto al original

- **Cadena por defecto: BSC testnet (`bsct`, chain 97)**, donde vive hoy
  toda la flota. BSC mainnet (`bnb`, 56) queda disponible con
  `--chain bnb` o el atajo `ecob`; `ecot` fija testnet explícitamente.
  El resto de cadenas heredadas se eliminó.
- **Contratos de la casa precargados**: GOLDT, GOLDVE, USD_g, GOLDG,
  MAIZ, el piloto USD_f, el Oráculo, FiatFRegistry/FiatFFactory, la
  Mesa de cristalización, MintPetition, GovernanceMint, los escrow y
  el resto de la pila verificada — la mayoría con su ABI real — más
  los **161 tokens de la serie ISO_f** sembrados desde el
  FiatFRegistry (ver `scripts/sembrar-isof.py`).
- **Custodia solo-entorno (innegociable)**: no hay firmantes
  registrados, ni keyfiles, ni app key, ni claves como argumento. La
  única vía de firma es la variable de entorno `PRIVATE_KEY`, en
  memoria y jamás escrita en disco. Sin ella, eco opera en **solo
  lectura** y cualquier escritura (`send`, `transact`, `sign`,
  `token approve/transfer`, `replay`) falla con un mensaje claro.
- **Fuera de la cerca, fuera**: eliminados los swaps
  (Uniswap/PancakeSwap/TraderJoe), el soporte de Compound y las
  alertas por Telegram. `subscribe` queda como flujo de eventos en
  crudo por pantalla (`--print`) o con `--post <url>` (pensado para
  ntfy y webhooks propios).

## Instalación

En un venv aislado (nunca en el venv general de web3.py):

```bash
python3 -m venv ~/venvs-eco
~/venvs-eco/bin/pip install -e ~/web3cli   # este repo, clonado en hpserver
~/venvs-eco/bin/eco --help
```

La primera ejecución crea `~/.eco/database/eco.sqlite` y la siembra
con las cadenas y los contratos de la casa. Para resembrar tras un
cambio de semillas: `eco db delete` y volver a ejecutar.

## Uso rápido (solo lectura, BSC testnet por defecto)

```bash
eco balance 0x1C59F50EF273f4C940Fd184097C19aDE92433F49   # saldo del creador
eco block latest                                          # último bloque
eco call usd_f name                                       # «Dólar estadounidense»
eco call usd_f totalSupply                                # suministro del piloto ISO_f
eco call eur_f name                                       # un ISO_f de la serie
eco contract list                                         # contratos sembrados
eco chain list                                            # cadenas disponibles
eco balance 0x1C59... --chain bnb                         # lo mismo en mainnet
```

## Escrituras (con firmante del entorno)

```bash
export PRIVATE_KEY=...        # solo en la sesión; nunca en ficheros
eco send <destino> 0.1 tbnb
eco transact <contrato> <funcion> <args...>
unset PRIVATE_KEY             # vuelta a solo lectura
```

Sin `PRIVATE_KEY`, esos comandos responden:
«Modo solo lectura: no hay firmante…».

## Suscripción a eventos

```bash
eco subscribe events --contracts usd_f --rpc wss://<nodo-ws>
eco subscribe blocks --post https://avisos.criptoinversiones.org/<tema>
```

`subscribe` exige un RPC con websocket (`wss://`). Con `--post`, cada
notificación se envía como JSON (`notification_data`,
`notification_type`, `tx_data`) a la URL indicada.

## Regenerar la semilla ISO_f

El FiatFRegistry es la única fuente de verdad de la serie. Si la
serie cambia, se regenera el módulo de semillas leyéndolo en vivo:

```bash
~/venvs-eco/bin/python scripts/sembrar-isof.py
eco db delete   # y resembrar en la siguiente ejecución
```

## Estructura

- `src/ecocli/` — la aplicación Cement (comandos y controladores).
- `src/ecocore/` — el núcleo: modelos (cadenas, contratos, direcciones),
  semillas de la casa y helpers de cadena.
- `scripts/` — utilidades de mantenimiento (siembra ISO_f).

## Licencia

MIT — véase `LICENSE`. La base original es web3cli de coccoinomane;
la atribución completa está en `NOTICE`.
