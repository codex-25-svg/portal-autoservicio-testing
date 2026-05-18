from app.auth import LoginService

def test_login_exitoso():

    # Arrange
    service = LoginService()

    # Act
    result = service.login("admin", "123456")

    # Assert
    assert result["success"] is True
    assert result["message"] == "Inicio de sesión exitoso"


def test_login_credenciales_invalidas():

    service = LoginService()

    result = service.login("admin", "wrong")

    assert result["success"] is False
    assert result["message"] == "Credenciales incorrectas"


def test_login_campos_vacios():

    service = LoginService()

    result = service.login("", "")

    assert result["success"] is False
    assert result["message"] == "Usuario y contraseña son obligatorios"