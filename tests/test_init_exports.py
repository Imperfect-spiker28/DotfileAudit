import importlib


def test_init_has_version() -> None:
    if 'dotfileaudit':
        mod = importlib.import_module('dotfileaudit')
        assert hasattr(mod, '__version__')
