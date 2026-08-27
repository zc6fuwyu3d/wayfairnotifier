#!/usr/bin/env python3
"""Run Wayfair notifier Tool"""
from src.app import run

if __name__ == "__main__":
    import asyncio
    asyncio.run(run())
