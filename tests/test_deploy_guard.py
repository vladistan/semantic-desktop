"""A preview deploy needs a Netlify site id; an empty one would create a new site."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent


@pytest.mark.skipif(shutil.which("just") is None, reason="just is not installed")
def test_deploy_preview_checks_the_site_id_before_the_upload():
    plan = subprocess.run(
        ["just", "--dry-run", "deploy-preview"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stderr.splitlines()
    guard = next(i for i, line in enumerate(plan) if line.startswith("test -n"))
    upload = next(i for i, line in enumerate(plan) if "netlify deploy" in line)
    assert guard < upload
