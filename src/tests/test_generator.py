from pathlib import Path
from projectforge.generator import project_structure

def test_project_generation(tmp_path):
    project_name = "test_project"

    project_structure(str(tmp_path / project_name))

    project = tmp_path / project_name

    assert project.exists()
    assert (project / "template" / "index.html").exists()
    assert (project / "static" / "css" / "style.css").exists()
    assert (project / "static" / "js" / "script.js").exists()
    assert (project / "assets" / "images").exists()
    assert (project / "README.md").exists()
    assert (project / ".gitignore").exists()
    
def test_invalid_project_name(tmp_path):
    project = tmp_path / "bad:name"

    result = project_structure(str(project))

    assert result is False
    assert not project.exists()
    
def test_existing_project(tmp_path):
    project = tmp_path / "existing_project"
    project.mkdir()

    result = project_structure(str(project))

    assert result is False
    assert project.exists()
    
def test_empty_project_name():
    result = project_structure("")

    assert result is False
    
def test_whitespace_project_name():
    result = project_structure("   ")

    assert result is False
    
def test_reserved_windows_name():
    result = project_structure("CON")

    assert result is False
    
def test_cleanup_on_failure(tmp_path, monkeypatch):
    project = tmp_path / "failed_project"

    original_mkdir = Path.mkdir

    def mock_mkdir(self, *args, **kwargs):
        if self.name == "static":
            raise OSError("Simulated failure")
        return original_mkdir(self, *args, **kwargs)

    monkeypatch.setattr(Path, "mkdir", mock_mkdir)

    result = project_structure(str(project))

    assert result is False
    assert not project.exists()
    
def test_html_content(tmp_path):
    project = tmp_path / "html_test"

    project_structure(str(project))

    html = (project / "template" / "index.html").read_text()

    assert "<!DOCTYPE html>" in html
    assert '<html lang="en">' in html
    assert '<meta charset="UTF-8">' in html
    assert "style.css" in html
    assert "script.js" in html
    
def test_css_content(tmp_path):
    project = tmp_path / "css_test"

    project_structure(str(project))

    css = (project / "static" / "css" / "style.css").read_text()

    assert "margin: 0" in css
    assert "padding: 0" in css
    assert "box-sizing: border-box" in css
    
def test_js_content(tmp_path):
    project = tmp_path / "js_test"

    project_structure(str(project))

    js = (project / "static" / "js" / "script.js").read_text()

    assert '"use strict"' in js
    assert "DOMContentLoaded" in js
    
def test_readme_content(tmp_path):
    project = tmp_path / "readme_test"

    project_structure(str(project))

    readme = (project / "README.md").read_text(encoding="utf-8")

    assert "# ProjectForge" in readme
    assert "Installation" in readme
    assert "Usage" in readme
    assert "Project Structure" in readme
    
def test_gitignore_content(tmp_path):
    project = tmp_path / "gitignore_test"

    project_structure(str(project))

    gitignore = (project / ".gitignore").read_text()

    assert "node_modules/" in gitignore
    assert ".env" in gitignore
    assert "*.log" in gitignore
    assert ".vscode/" in gitignore