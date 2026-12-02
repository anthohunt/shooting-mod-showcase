import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_readme  # noqa: E402


def write(root: Path, en: str, fr: str) -> Path:
    (root / "README.md").write_text(en, encoding="utf-8")
    (root / "README.fr.md").write_text(fr, encoding="utf-8")
    return root


def test_repository_readmes_pass():
    assert check_readme.check_files() == []


def test_section_count_mismatch_is_reported(tmp_path):
    root = write(tmp_path, "## A\n## B\n", "## A\n")
    assert any("section count" in e for e in check_readme.check_files(root))


def test_broken_relative_image_is_reported(tmp_path):
    root = write(tmp_path, "![x](docs/img/missing.png)\n", "")
    assert any("missing.png" in e for e in check_readme.check_files(root))


def test_existing_relative_image_passes(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.png").write_bytes(b"x")
    root = write(tmp_path, '<img src="docs/a.png">\n', "![a](docs/a.png)\n")
    assert check_readme.check_files(root) == []


def test_private_data_in_readmes_is_reported(tmp_path):
    root = write(tmp_path, "contact: someone@private-domain.fr\n", "path /home/someone/x and 192.168.1.10\n")
    errors = check_readme.check_files(root)
    assert any("e-mail" in e for e in errors)
    assert any("local path" in e for e in errors)
    assert any("IPv4" in e for e in errors)


def test_external_links_are_not_checked_offline(tmp_path):
    root = write(tmp_path, "[site](https://example.invalid/)\n", "<https://example.invalid/>\n")
    assert check_readme.check_files(root) == []


def test_private_data_in_other_files_is_reported(tmp_path):
    root = write(tmp_path, "", "")
    (tmp_path / "settings.json").write_text('{"email": "someone@private-domain.fr"}', encoding="utf-8")
    assert any("settings.json" in e and "e-mail" in e for e in check_readme.check_files(root))


def test_sample_addresses_are_allowed(tmp_path):
    root = write(tmp_path, "", "")
    (tmp_path / "notes.md").write_text("x@example.com 1+a@users.noreply.github.com", encoding="utf-8")
    assert check_readme.check_files(root) == []


def test_image_in_only_one_readme_is_reported(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.png").write_bytes(b"x")
    root = write(tmp_path, "![a](docs/a.png)\n", "no image\n")
    assert any("only one README" in e for e in check_readme.check_files(root))
