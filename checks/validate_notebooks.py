"""Check the public notebook/reader delivery without model calls (#65)."""

from html.parser import HTMLParser
from pathlib import Path

import nbformat

ROOT = Path(__file__).parents[1]


class CodeBlocks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "pre":
            self.current = []

    def handle_endtag(self, tag):
        if tag == "pre" and self.current is not None:
            self.blocks.append("".join(self.current).rstrip("\n"))
            self.current = None

    def handle_data(self, text):
        if self.current is not None:
            self.current.append(text)


def check_reader(path, code):
    reader = CodeBlocks()
    reader.feed(path.with_suffix(".html").read_text(encoding="utf-8"))
    cursor = 0
    for cell in code:
        while cursor < len(reader.blocks) and reader.blocks[
            cursor
        ] != cell.source.rstrip("\n"):
            cursor += 1
        assert cursor < len(reader.blocks), (
            f"Reader code differs from notebook: {path.name}"
        )
        cursor += 1


def check_token_notebook():
    """The optional token notebook: https://github.com/craigtrim/COSC-650-CORE/issues/3"""
    path = ROOT / "week-00" / "claude_pro_token.ipynb"
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    code = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert all(not cell.outputs and cell.execution_count is None for cell in code)
    assert "%pip install -q --upgrade cosc-650-core" in code[0].source
    assert "create_token()" in code[1].source
    assert "userdata.get('CLAUDE_CODE_OAUTH_TOKEN')" in code[-1].source
    check_reader(path, code)
    print("Week 0: valid optional token notebook, faithful reader")


def main():
    notebooks = sorted(ROOT.glob("week-*/*_starter.ipynb"))
    assert len(notebooks) == 8, "Expected one maintained starter for each course week"
    for week, path in enumerate(notebooks, start=1):
        assert path.parent.name == f"week-{week:02d}"
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        code = [cell for cell in notebook.cells if cell.cell_type == "code"]
        assert all(not cell.outputs and cell.execution_count is None for cell in code)
        assert any("TODO (you)" in cell.source for cell in notebook.cells)
        # COSC-650#96: only model-dependent weeks need the course adapter.
        if week <= 2:
            assert "cosc650_core" not in "\n".join(cell.source for cell in code)
            assert "cosc-650-core" not in code[0].source
            assert "CLAUDE_CODE_OAUTH_TOKEN" not in "\n".join(
                cell.source for cell in code
            )
            dependencies = ("tiktoken",) if week == 1 else (
                "transformers", "torch", "numpy", "matplotlib"
            )
            assert all(dependency in code[0].source for dependency in dependencies)
        else:
            assert "%pip install -q --upgrade cosc-650-core" in code[0].source
            assert "cosc650_core.__version__" in code[0].source
            assert "cosc650_core.__file__" in code[0].source
            assert "userdata.get('CLAUDE_CODE_OAUTH_TOKEN')" in code[0].source
            assert "os.environ.pop('CLAUDE_CODE_OAUTH_TOKEN', None)" in code[0].source
        check_reader(path, code)
        print(f"Week {week}: valid starter, unfinished student work, faithful reader")
    check_token_notebook()
    assert not list(ROOT.glob("week-*/*_solution.ipynb")), (
        "Instructor solutions are private"
    )


if __name__ == "__main__":
    main()
