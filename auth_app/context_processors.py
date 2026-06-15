from biens.utils import menu   # à adapter selon où se trouve votre menu

def get_menu_context(request):
    return {'mainmenu': menu}
def get_menu_context(request):
    menu = [
        {'title': "Accueil", 'url_name': 'home'},
        {'title': "Ajouter un bien", 'url_name': 'add_bien'},
        # {'title': "Contact", 'url_name': 'contact'},  # supprimé
    ]
    return {'mainmenu': menu}