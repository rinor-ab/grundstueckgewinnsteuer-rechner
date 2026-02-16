"""Canton engine registry – maps canton codes to engine instances."""

from __future__ import annotations

from grundstueckgewinnsteuer.engine.base import CantonEngine

# Lazy-loaded registry
_REGISTRY: dict[str, type[CantonEngine]] = {}


def register(canton_code: str, engine_cls: type[CantonEngine]) -> None:
    _REGISTRY[canton_code.upper()] = engine_cls


def get_engine(canton_code: str) -> CantonEngine:
    """Return an instantiated engine for the given canton code."""
    code = canton_code.upper()
    if code not in _REGISTRY:
        raise KeyError(f"No engine registered for canton '{code}'. Available: {list(_REGISTRY.keys())}")
    return _REGISTRY[code]()


def available_cantons() -> list[str]:
    return sorted(_REGISTRY.keys())


# --- Auto-register known cantons ---
def _auto_register() -> None:
    from grundstueckgewinnsteuer.cantons.sh import SchaffhausenEngine  # noqa: E402

    register("SH", SchaffhausenEngine)

    try:
        from grundstueckgewinnsteuer.cantons.zh import ZuerichEngine  # noqa: E402

        register("ZH", ZuerichEngine)
    except ImportError:
        pass

    try:
        from grundstueckgewinnsteuer.cantons.be import BernEngine  # noqa: E402

        register("BE", BernEngine)
    except ImportError:
        pass

    try:
        from grundstueckgewinnsteuer.cantons.lu import LuzernEngine  # noqa: E402

        register("LU", LuzernEngine)
    except ImportError:
        pass


_auto_register()
