# -*- coding: utf-8 -*-
"""
This file is kept only for backward compatibility.
The distribution is now managed by uv (see pyproject.toml).
This file is used for:
1. Github to index the dependents
2. pip install -e . (for compatibility)

For development with proper dependency management, use:
  uv sync
  uv run pytest

For building/installing via pip:
  pip install -e .
"""
from setuptools import setup

setup(name="pipen-filters")
