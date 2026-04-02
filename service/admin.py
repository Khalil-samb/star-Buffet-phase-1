from django.contrib import admin
from.models import Traiteur

# Register your models here.
@admin.register(Traiteur)
class Traiteur(admin.ModelAdmin):
    list_display = ('nom_complet', 'email', 'date_creation', 'est_actif', 'image')
    list_filter = ('est_actif', 'date_creation')
    search_fields = ('nom_complet', )
    