# Setup

## 🔧 .venv

### Creating a virtual environment

```bash
python -m venv .venv
```

### Command to activate virtual environment

```bash
source .venv/Scripts/activate    # bash
.venv/Scripts/activate.bat       # cmd
.venv/Scripts/Activate.ps1       # PowerShell
```

### Update Python version in virtual environment

1. Activate the current virtual environment and update requirements.txt if necessary:

```bash
source .venv/bin/activate
pip freeze > requirements.txt
deactivate
```

2. Install new Python version (if not already installed)
3. Check the installed Python versions:

```bash
py -0                           # PowerShell
```

4. Remove the existing virtual environment and create a new one using the desired Python version:

```bash
rm -rf .venv
py -3.13 -m venv .venv          # PowerShell
```

5. Activate the new virtual environment and reinstall dependencies:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

6. Verify the Python version:

```bash
python --version
```

> Replace 3.13 with the desired Python version. Make sure the corresponding Python version is installed before creating the virtual environment.

## 📦 Python dependencies

### Updating requirements.txt with pipreqs

Use `pipreqs` to automatically generate `requirements.txt` based on imports found in the project source code.

1. Install `pipreqs`:

```bash
pip install pipreqs
```

2. Generate or update `requirements.txt`:

```bash
pipreqs --mapping-file package-mapping.txt --ignore .venv --force .
```

3. Review the generated `requirements.txt` manually:
   - Verify that all required packages are listed and package names are correct.
   - Add dependencies that `pipreqs` cannot detect automatically, such as build tools (e.g. PyInstaller).
   - Check that the listed versions are compatible with the project.
   - Remove any unused dependencies.

## 🏗️ Building with PyInstaller

Install or update PyInstaller:

```bash
pip install -U pyinstaller
```

### Using the spec file

The recommended way to build the application is to use the project's `main.spec` file:

```bash
pyinstaller --clean --noconfirm main.spec
```

### Building without the spec file

Alternatively, you can build the application directly from the entry point:

```bash
pyinstaller \
    --clean \
    --noconsole \
    --onefile \
    --name "MediaDownloader" \
    --icon "src/ui/resources/icons/app.ico" \
    --add-data "src/ui/resources;src/ui/resources" \
    --collect-all yt_dlp \
    --collect-all yt_dlp_ejs \
    src/main.py
```

The generated executable will be available in the `dist` directory.

## 🧩 VS Code

### Select Interpreter

1. Enter <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> in your vscode.

2. Locate your Virtual Environment:  
   **Python: Select Interpreter > Enter interpreter path... > _select_**

3. Once you locate your virtual env select your python version:  
   **.venv\Scripts\python.exe**.

4. Now in your project you will see `.vscode` directory created open `settings.json` inside of it and add:  
   **"python.terminal.activateEnvironment": true**

5. Now restart the terminal.

### Extensions

- [Python Environments](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-python-envs)
- [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance)
- [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
- [Python Debugger](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy)
- [Qt for Python](https://marketplace.visualstudio.com/items?itemName=seanwu.vscode-qt-for-python)
- [Ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)
- [Sort CSS](https://marketplace.visualstudio.com/items?itemName=piyushsarkar.sort-css-properties)
- [Terminals Manager](https://marketplace.visualstudio.com/items?itemName=fabiospampinato.vscode-terminals)

## ⚙️ .vscode

### settings.json

```json
{
  "search.exclude": {
    "**/.venv": true
  },
  "workbench.editorAssociations": {
    "*.svg": "default"
  },
  "files.associations": {
    "*.spec": "python"
  },
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe",
  "python.terminal.activateEnvironment": true,
  "files.insertFinalNewline": true,
  "editor.rulers": [125],
  "python.testing.unittestArgs": ["-v", "-s", "./tests", "-p", "test_*.py"],
  "python.testing.pytestEnabled": false,
  "python.testing.unittestEnabled": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.codeActionsOnSave": {
      "source.fixAll": "explicit",
      "source.organizeImports": "explicit"
    }
  },
  "[qss]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.tabSize": 2
  },
  "ruff.lineLength": 125,
  "ruff.organizeImports": true,
  "ruff.configuration": {
    "lint": {
      "ignore": ["BLE001", "D202", "UP035", "TRY002", "PLW1510"],
      "isort": {
        "lines-after-imports": 2
      }
    },
    "format": {
      "quote-style": "double"
    }
  },
  "sortcss.sortingStrategy": "concentric-css"
}
```

### terminals.json

- [Terminals Manager](https://marketplace.visualstudio.com/items?itemName=fabiospampinato.vscode-terminals)
- [Integrated Terminal colors](https://code.visualstudio.com/api/references/theme-color?color-formats#integrated-terminal-colors)

```json
{
  "autorun": true,
  "autokill": true,
  "terminals": [
    {
      "name": "app",
      "icon": "terminal",
      "color": "terminal.ansiMagenta",
      "commands": ["source .venv/Scripts/activate", "python src/main.py"],
      "execute": false,
      "shellPath": "C:\\Program Files\\Git\\bin\\bash.exe"
    },
    {
      "name": "root",
      "icon": "file-directory",
      "color": "terminal.ansiGreen",
      "shellPath": "C:\\Program Files\\Git\\bin\\bash.exe"
    }
  ]
}
```

### launch.json

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "python src/main.py",
      "type": "debugpy",
      "request": "launch",
      "program": "src/main.py",
      "console": "integratedTerminal",
      "justMyCode": false,
      "env": {
        "ENVIRONMENT": "development"
      }
    }
  ]
}
```
