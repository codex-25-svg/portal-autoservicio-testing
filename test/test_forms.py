from app.forms import FormValidator

def test_formulario_valido():

    validator = FormValidator()

    result = validator.validate_contact_form(
        "Carlos",
        "carlos@gmail.com",
        "Necesito soporte urgente"
    )

    assert result == "Formulario válido"


def test_nombre_obligatorio():

    validator = FormValidator()

    result = validator.validate_contact_form(
        "",
        "correo@gmail.com",
        "Mensaje correcto"
    )

    assert result == "El nombre es obligatorio"


def test_correo_invalido():

    validator = FormValidator()

    result = validator.validate_contact_form(
        "Juan",
        "correo_invalido",
        "Mensaje correcto"
    )

    assert result == "Correo electrónico inválido"


def test_mensaje_corto():

    validator = FormValidator()

    result = validator.validate_contact_form(
        "Juan",
        "juan@gmail.com",
        "Hola"
    )

    assert result == "El mensaje debe tener al menos 10 caracteres"