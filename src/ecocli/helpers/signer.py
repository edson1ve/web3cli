"""Resolución del firmante en eco: SOLO desde el entorno.

Regla de custodia de la casa (innegociable): la clave privada nunca
se pasa como argumento, nunca se lee de un fichero del repo y nunca
se guarda en disco (ni en claro ni cifrada con una app key). La
única vía es la variable de entorno PRIVATE_KEY, la misma
convención que ecosdk (Client.from_env).

El firmante devuelto es un objeto en memoria, válido solo durante
el proceso; jamás se persiste en la base de datos. Si la variable
no está definida, eco opera en modo solo lectura y las escrituras
fallan con un mensaje claro.
"""

import os
from typing import Optional

from ecocli.exceptions import SignerNotResolved
from ecocli.framework.app import App
from ecocore.models.signer import Signer

ENV_VAR = "PRIVATE_KEY"

MENSAJE_SOLO_LECTURA = (
    "Modo solo lectura: no hay firmante. Para habilitar las escrituras "
    f"define la variable de entorno {ENV_VAR} con la clave privada del "
    "firmante (eco nunca pide la clave como argumento ni la guarda en disco)."
)


def get_env_signer(app: App) -> Optional[Signer]:
    """Devuelve el firmante definido por la variable de entorno
    PRIVATE_KEY, o None si no está definida (modo solo lectura)."""
    key = os.environ.get(ENV_VAR)
    if not key or not key.strip():
        return None
    try:
        return Signer.instantiate_encrypt("entorno", key.strip(), app.app_key)
    except Exception:
        raise SignerNotResolved(
            f"La variable de entorno {ENV_VAR} no contiene una clave "
            "privada válida."
        )


def require_signer(app: App) -> Signer:
    """Devuelve el firmante del entorno o falla con el mensaje de
    solo lectura. Para los puntos de entrada de escritura."""
    signer = getattr(app, "signer", None)
    if signer is None:
        raise SignerNotResolved(MENSAJE_SOLO_LECTURA)
    return signer
