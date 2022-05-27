#!/usr/bin/env bash
# Quick helper for inspecting the last few entries without loading a GUI.
python -m src.cli list | head -n 10
