"""
Project settings and path configurations.

This module defines the directory structure and environment file paths
used across the orderflux-ai project to ensure consistent file access.
"""
from pathlib import Path

ROOT_DIR: Path = Path(__file__).parent.parent

ENV_FILE: Path = ROOT_DIR.joinpath(".env")

PROJECT_DIR: Path = ROOT_DIR.joinpath("src")

CONFIG_DIR: Path = PROJECT_DIR.joinpath("config")