# PortalAutoService

Proyecto académico desarrollado para la asignatura de
Pruebas y Aseguramiento de Calidad de Software (IS489).

## Descripción

PortalAutoService es una implementación hipotética de un
portal web de autoservicio orientado a validar procesos
de autenticación, navegación, formularios y manejo de errores.

El proyecto incluye:

- Implementación de funcionalidades básicas
- Pruebas unitarias automatizadas
- Cobertura de código
- Integración continua con GitHub Actions

---
## Funcionalidades

- Inicio de sesión
- Validación de formularios
- Navegación entre páginas
- Manejo de mensajes de error

## Tecnologías utilizadas

- Python 3.14
- Pytest
- Pytest-Cov
- GitHub Actions

---
## Ejecución

```bash
pip install -r requirements.txt
pytest

## Estructura del proyecto

```plaintext
portal-autoservicio/
│
├── app/
│   ├── auth.py
│   ├── forms.py
│   ├── navigation.py
│   └── messages.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_forms.py
│   ├── test_navigation.py
│   └── test_messages.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── requirements.txt
├── pyproject.toml
└── README.md