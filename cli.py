#!/usr/bin/env python3
"""CLI entry point for Análise de Editais e Licitações."""

import argparse
import sys

from version import __version__


def main():
    parser = argparse.ArgumentParser(
        description="Análise de Editais e Licitações - Sistema de análise com IA"
    )
    parser.add_argument(
        "--version", "-v",
        action="version",
        version=f"analise-editais {__version__}",
    )

    args = parser.parse_args()

    # Default behavior when no arguments are provided
    parser.print_help()


if __name__ == "__main__":
    main()
