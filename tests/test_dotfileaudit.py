from pathlib import Path

from dotfileaudit.auditor import audit_dotfiles


def test_clean_dotfiles_pass(tmp_path: Path) -> None:
    (tmp_path / ".gitignore").write_text(".env\n.DS_Store\n__pycache__/\n", encoding="utf-8")
    (tmp_path / ".editorconfig").write_text(
        "root = true\n\n[*]\ncharset = utf-8\nend_of_line = lf\n",
        encoding="utf-8",
    )
    (tmp_path / ".gitattributes").write_text("* text=auto\n", encoding="utf-8")

    report = audit_dotfiles(tmp_path)
    assert report.passed
    assert report.findings == []
    assert report.checked_files == [".gitignore", ".editorconfig", ".gitattributes"]


def test_flags_missing_env_ignore_and_bad_editorconfig(tmp_path: Path) -> None:
    (tmp_path / ".gitignore").write_text("dist/\ndist/\n", encoding="utf-8")
    (tmp_path / ".editorconfig").write_text("[*]\nindent_style = space\n", encoding="utf-8")

    report = audit_dotfiles(tmp_path)
    rule_ids = {f.rule_id for f in report.findings}
    assert not report.passed
    assert "DF001" in rule_ids
    assert "DF002" in rule_ids
    assert "DF003" in rule_ids
    assert "DF004" in rule_ids
