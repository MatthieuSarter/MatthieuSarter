set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]

out := "site/dist"

# List available recipes
default:
    @just --list

# Build the HTML page from README.md
build:
    uv run site/build.py --out {{out}}

# Build then serve locally on http://localhost:8000
serve port="8000": build
    uv run python -m http.server {{port}} --directory {{out}}

# Remove build output
clean:
    uv run python -c "import shutil; shutil.rmtree('{{out}}', ignore_errors=True)"
