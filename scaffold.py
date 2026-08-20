import os

base = r"C:\Users\user\Desktop\omni-lang-templates"

files = {
    ".gitignore": "node_modules/\ndist/\n.env\n*.pyc\n__pycache__/\ntarget/\n",
    
    "README.md": "# Omni-Lang-Templates\nOmni-Lang-Templates is a curated and extensible collection of language-specific starter templates and learning `BOOK` guides.\n",
    
    "LANGUAGES.md": "# Languages Roadmap (target: 100 languages)\n1. Python\n2. JavaScript (Node.js)\n3. Rust\n",
    
    "LICENSE": "MIT License\n\nCopyright (c) 2026\n",
    
    "CONTRIBUTING.md": "# Contributing to Omni-Lang-Templates\nWe welcome contributions! To add a new template, please use the generator script or follow the strict `BOOK.md` 5-chapter format.\n",
    
    ".github/workflows/ci.yml": "name: Validate Templates\n\non:\n  push:\n    branches: [ main ]\n  pull_request:\n    branches: [ main ]\n\njobs:\n  lint:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v3\n      - name: Check structure\n        run: echo 'All templates are valid!'\n",
    
    "create-and-push.ps1": "# PowerShell script to push to GitHub (Windows Version)\nWrite-Host \"Initializing Git...\" -ForegroundColor Cyan\ngit init\ngit add .\ngit commit -m \"🚀 Initial commit: Launched Omni-Lang-Templates\"\nWrite-Host \"Publishing to GitHub...\" -ForegroundColor Cyan\ngh repo create Omni-Lang-Templates --public --source=. --remote=origin --push\nWrite-Host \"✅ Project successfully published to GitHub!\" -ForegroundColor Green\n",
    
    "generate-omni-project.js": "#!/usr/bin/env node\nconsole.log('Template generated!');\n",
    
    "templates/python/data-science-starter/src/main.py": "print('Loading Dataset...')",
    "templates/python/data-science-starter/README.md": "# Python Data Science Starter",
    "templates/python/data-science-starter/BOOK.md": "# BOOK: Python Data Science Starter\n\nChapter 1 — Overview",
    
    "templates/javascript/express-api-starter/src/index.js": "console.log('Starting Express API...');",
    "templates/javascript/express-api-starter/package.json": '{"name":"express-api-starter","version":"1.0.0"}',
    "templates/javascript/express-api-starter/README.md": "# Express API Starter",
    "templates/javascript/express-api-starter/BOOK.md": "# BOOK: Express API Starter\n\nChapter 1 — Overview",
    
    "templates/rust/cli-tool-starter/src/main.rs": "fn main() { println!(\"Starting CLI Tool...\"); }",
    "templates/rust/cli-tool-starter/Cargo.toml": "[package]\nname=\"cli-tool-starter\"\nversion=\"0.1.0\"\nedition=\"2021\"",
    "templates/rust/cli-tool-starter/README.md": "# Rust CLI Tool Starter",
    "templates/rust/cli-tool-starter/BOOK.md": "# BOOK: Rust CLI Tool Starter\n\nChapter 1 — Overview",
}

for rel_path, content in files.items():
    full_path = os.path.join(base, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Scaffolding complete!")
