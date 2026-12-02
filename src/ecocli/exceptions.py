class EcoError(Exception):
    """Generic CLI errors"""

    pass


class InvalidConfig(EcoError):
    """When any configuration value cannot be found"""

    pass


class SignerNotResolved(EcoError):
    """When a signer cannot be resolved. In eco the only signer
    source is the PRIVATE_KEY environment variable; see
    ecocli.helpers.signer"""

    pass
