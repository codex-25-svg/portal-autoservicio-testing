from app.messages import MessageService

def test_error_404():

    service = MessageService()

    result = service.get_error_message(404)

    assert result == "Recurso no encontrado"


def test_error_desconocido():

    service = MessageService()

    result = service.get_error_message(999)

    assert result == "Error desconocido"