#!/usr/bin/env python3
"""Compatibility entrypoint; implementation lives in the pinned Factory."""
import importlib.util
from pathlib import Path

_spec=importlib.util.spec_from_file_location("factory_site",Path(__file__).with_name("factory-site.py"))
_binding=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_binding)
_component=_binding.load(Path(__file__).name)

def __getattr__(name):
    return getattr(_component,name)

if __name__=="__main__":
    raise SystemExit(_component.main())
