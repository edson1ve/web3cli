from typing import List

from ecocore.models.types import ContractFields
from ecocore.seeds.contracts import (
    bnb_contract_seeds,
    bsct_contract_seeds,
    bsct_isof_seeds,
)

all: List[ContractFields] = (
    bnb_contract_seeds.all + bsct_contract_seeds.all + bsct_isof_seeds.all
)
