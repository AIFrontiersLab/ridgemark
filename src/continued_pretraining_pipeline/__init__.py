"""Continued Pretraining Pipeline: governed reference service.

Building a Robust Continued Pretraining Pipeline for Domain-Specific Language Adaptation

Public entry points:

* ``build_container`` - wire the full object graph from settings.
* ``run`` - execute a single request and return the outcome as a dict.
"""

from continued_pretraining_pipeline.application.pipeline import run
from continued_pretraining_pipeline.container import build_container
from continued_pretraining_pipeline.version import __version__

__all__ = ["__version__", "build_container", "run"]
