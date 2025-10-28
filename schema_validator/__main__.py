#!/usr/bin/env python3
"""Allow running as a module: python -m schema_validator_pkg"""
import sys
from .validate_schema import main

if __name__ == '__main__':
    sys.exit(main())
