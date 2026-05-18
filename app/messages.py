class MessageService:

    def get_error_message(self, code):

        errors = {
            404: "Recurso no encontrado",
            401: "Acceso no autorizado",
            500: "Error interno del servidor"
        }

        return errors.get(code, "Error desconocido")