# SecureApp - Verificación de contraseñas (TDD + BDD)

Este proyecto implementa un verificador simple de contraseñas aplicando TDD y BDD.

## Reglas
- Si la contraseña está vacía: "Password required"
- Si tiene al menos 8 caracteres, incluye una mayúscula y al menos un número: "Weak password"
- En cualquier otro caso: "Invalid password"

## Estructura
- `app.py`: implementación de `check_password_strength`
- `test_password.py`: pruebas unitarias y steps de BDD (pytest-bdd)
- `password.feature`: escenario BDD (Gherkin) en español

## Requisitos
- Python 3.11+ (probado en 3.13)
- Paquetes: `pytest`, `pytest-bdd`

Instalación (opcional, usando venv):

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Ejecutar pruebas
```powershell
pytest -q
```

## Ejecutar app (demo)
```powershell
python app.py
```

## Notas
- BDD implementado con pytest-bdd, paso Given admite cadena vacía.
- Tests y escenarios cubren vacío, débil e inválido.
