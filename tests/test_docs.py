from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def read_text(relative_path: str) -> str:
    return (PROJECT_ROOT / relative_path).read_text(encoding="utf-8")


def test_readme_describes_only_current_scope() -> None:
    readme = read_text("README.md")

    guide = read_text("GUIDE.md")
    assert "GUIDE.md#status" in readme
    assert "four labeled queries" in readme
    assert "foundational-search find --mode semantic" in readme
    assert "foundational-evaluate" in readme
    assert "Bare-bones Python package scaffold" not in readme
    assert "Local `.txt` document loader" in guide
    assert "Inverted index for exact keyword lookup" in guide
    assert "Keyword search" in guide
    assert "Transparent ranking" in guide
    assert "Example corpus" in guide
    assert "Judged-query evaluation" in guide
    assert "Standard-library web UI" in guide
    assert "Optional expansion using a small synonym dictionary" in guide
    assert "Planned:\n\n- Larger corpus support" in guide
    assert "## Status" in guide


def test_changelog_has_no_old_progress_ledger() -> None:
    changelog = read_text("CHANGELOG.md")

    assert "This project history has been reset" in changelog
    assert "minimal keyword search prototype" in changelog
    assert "Not Yet Implemented" in changelog


def test_architecture_lists_current_runtime_path() -> None:
    architecture = read_text("docs/architecture.md")

    assert "loader.py" in architecture
    assert "index.py" in architecture
    assert "ranking.py" in architecture
    assert "search.py" in architecture
    assert "semantic.py" in architecture
    assert "evaluation.py" in architecture
    assert "web.py" in architecture
    assert "data/example_corpus" in architecture
    assert "evaluation" in architecture
    assert "larger corpus support" in architecture


def test_contributing_keeps_scope_honest() -> None:
    contributing = read_text("CONTRIBUTING.md")

    assert "The change does not describe planned features as completed." in contributing
