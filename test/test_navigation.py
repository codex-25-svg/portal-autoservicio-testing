from app.navigation import NavigationService

def test_navegacion_exitosa():

    nav = NavigationService()

    result = nav.navigate_to("perfil")

    assert result == "Navegando a perfil"


def test_pagina_inexistente():

    nav = NavigationService()

    result = nav.navigate_to("admin")

    assert result == "Página no encontrada"