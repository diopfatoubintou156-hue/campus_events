from .models import Category

def categories_menu(request):
    """
    Ajoute la liste des catégories au contexte global pour le menu.
    """
    return {
        "categories_menu": Category.objects.all()
    }
