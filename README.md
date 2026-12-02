# TaskManagerProject

## Setup

Create a virtual environment from the project directory:

```powershell
python -m venv venv
```

Activate it in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

In Command Prompt, activate it with:

```bat
venv\Scripts\activate.bat
```

On macOS or Linux, activate it with:

```sh
source venv/bin/activate
```

Once the virtual environment is active, install the project dependencies:

```sh
python -m pip install -r requirements.txt
```

## Run the application

```sh
python app.py
```

## Run the tests

```sh
python -m pytest
```
