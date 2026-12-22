import os
from pathlib import Path
import subprocess
import sys

import pytest


HERE = Path(__file__).resolve().parent
SCRIPTS = sorted(HERE.glob('[0-9][0-9]_*.py'))


def test_example_inventory():
    numbers = [int(path.name[:2]) for path in SCRIPTS]
    assert numbers == list(range(1, 16))


@pytest.mark.parametrize('script', SCRIPTS, ids=lambda path: path.name)
def test_example(script, tmp_path):
    env = os.environ.copy()
    env['PYTHONPATH'] = str(HERE.parent)
    env['PYTHONIOENCODING'] = 'utf-8'
    env.pop('PYTHONOPTIMIZE', None)
    result = subprocess.run(
        [sys.executable, str(script)], cwd=tmp_path, env=env,
        capture_output=True, encoding='utf-8', timeout=30,
    )
    assert result.returncode == 0, (
        f'{script.name}\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}'
    )
    assert result.stdout.strip(), f'{script.name} 没有打印演示结果'
