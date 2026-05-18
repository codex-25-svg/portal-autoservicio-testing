class FormValidator:

    def validate_contact_form(self, name, email, message):

        if not name:
            return "El nombre es obligatorio"

        if "@" not in email:
            return "Correo electrónico inválido"

        if len(message) < 10:
            return "El mensaje debe tener al menos 10 caracteres"

        return "Formulario válido"