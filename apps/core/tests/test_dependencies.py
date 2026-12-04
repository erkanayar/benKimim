import tomllib

from django.conf import settings
from django.test import SimpleTestCase


def _requirements(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return sorted(
        line.strip() for line in lines if line.strip() and not line.strip().startswith(("#", "-r"))
    )


class DependencySyncTests(SimpleTestCase):
    """Vercel installs from pyproject.toml; local setup uses requirements.txt."""

    def test_pyproject_matches_requirements(self):
        base = settings.BASE_DIR
        with open(base / "pyproject.toml", "rb") as fh:
            pyproject = sorted(tomllib.load(fh)["project"]["dependencies"])
        self.assertEqual(pyproject, _requirements(base / "requirements.txt"))
