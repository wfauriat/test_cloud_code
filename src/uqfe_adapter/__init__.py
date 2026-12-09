"""uqfe_adapter: Thin bridge exposing ufe models to uqkit."""

from uqfe_adapter.model import (
    SteadyCylinderModel,
    UnsteadyCylinderModel,
    get_fe_mass_matrix,
    get_fe_uv_mass_matrix,
)

__version__ = "0.1.0"

__all__ = [
    "SteadyCylinderModel",
    "UnsteadyCylinderModel",
    "__version__",
    "get_fe_mass_matrix",
    "get_fe_uv_mass_matrix",
]
