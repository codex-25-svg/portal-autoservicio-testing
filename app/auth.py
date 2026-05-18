class LoginService:

    def login(self, username, password):

        if not username or not password:
            return {
                "success": False,
                "message": "Usuario y contraseña son obligatorios"
            }

        if username == "admin" and password == "123456":
            return {
                "success": True,
                "message": "Inicio de sesión exitoso"
            }

        return {
            "success": False,
            "message": "Credenciales incorrectas"
        }