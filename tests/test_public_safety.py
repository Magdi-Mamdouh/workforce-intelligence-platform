from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BANNED_TERMS = [
    "care" + "lines",
    "new" + "ell",
    "analyst_" + "qacs",
    "_cl_" + "forecast",
    "_cl_ai_" + "qa_agent",
    "data" + "bricks",
    "549" + "529" + "972" + "028" + "9989",
    "magdi" + "." + "mohamed",
    "new" + "ell" + "co",
    "/work" + "space/users",
    "/vol" + "umes",
    "da" + "pi",
]


def test_repository_text_does_not_contain_private_identifiers():
    checked_files = []
    for path in ROOT.rglob("*"):
        if path.is_dir():
            continue
        if any(part in {".git", ".venv", "node_modules", "__pycache__", "dist"} for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8").lower()
        except UnicodeDecodeError:
            continue
        checked_files.append(path)
        for term in BANNED_TERMS:
            assert term not in text, f"Private identifier found in {path.relative_to(ROOT)}"
    assert checked_files
