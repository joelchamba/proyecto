#!/usr/bin/env python
"""Utilidad de administración de Django para Huerto escolar."""
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "huerto_escolar.config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
