"""Run all Week 12–17 notebook unit tests offline.
Usage from the repository root: python tests/run_notebook_tests.py
Requires: openai, pydantic, requests, pymupdf.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Финальный блокнот с результатами имеет приоритет.
paths = [ROOT / 'src' / name for name in (
    'AI_Research_Assistant_Week17_final.ipynb',
    'AI_Research_Assistant_Week17.ipynb',
)]
notebook = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else next((p for p in paths if p.is_file()), None)
if notebook is None or not notebook.is_file():
    raise SystemExit('Week 17 notebook not found. Put it in src/ or pass its path.')

cells = json.loads(notebook.read_text(encoding='utf-8'))['cells']
# Не подключаем Colab Secrets и не создаём реального API-клиента.
import os
from openai import OpenAI, OpenAIError
from pydantic import BaseModel, Field, ValidationError
import requests
import re
from unittest.mock import Mock, patch
import unittest
import tempfile
OPENAI_KEY = OPENALEX_KEY = None
MODEL = 'gpt-4o-mini'
client = None

# Выполняем определения и тесты, но не ячейки реальных запросов и установки пакетов.
# Тесты используют patch('__main__....'), поэтому запускайте этот файл как скрипт.
indices = [4,5,6,7,8,9,10,12,13,15,17,19,21,23,25,27,29,30,37,39]
if len(cells) < 42 or 'class Week17Tests' not in ''.join(cells[39]['source']):
    raise SystemExit('Unexpected notebook layout: use the original Week 17 notebook or its executed copy.')
with tempfile.TemporaryDirectory() as temp_dir:
    original_dir = os.getcwd()
    try:
        os.chdir(temp_dir)
        for index in indices:
            if cells[index]['cell_type'] != 'code':
                raise SystemExit(f'Unexpected cell type at index {index}')
            exec(compile(''.join(cells[index]['source']), f'{notebook.name}:cell-{index}', 'exec'), globals())
    finally:
        os.chdir(original_dir)

results = [result, result13, result14, result15, result16, result17]
total = sum(r.testsRun for r in results)
success = sum(r.testsRun - len(r.failures) - len(r.errors) - len(r.skipped) - len(r.expectedFailures) for r in results)
print(f'FINAL OFFLINE TEST RESULT: {success}/{total}')
sys.exit(0 if total == 51 and success == total and all(r.wasSuccessful() for r in results) else 1)
