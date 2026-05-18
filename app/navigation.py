class NavigationService:

    valid_pages = [
        "inicio",
        "perfil",
        "solicitudes",
        "configuracion"
    ]

    def navigate_to(self, page):

        if page in self.valid_pages:
            return f"Navegando a {page}"

        return "Página no encontrada"