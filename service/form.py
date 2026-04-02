from django import forms
from .models import Traiteur

class TraiteurForm(forms.ModelForm):
    class Meta:
        model = Traiteur
        fields = ['nom_complet', 'specialites', 'description', 'adresse', 'email', 'telephone', 'image', 'annees_experience']
        widgets = {
            'nom_complet': forms.TextInput(attrs={
                'placeholder': 'Nom complet'
            }),
            'specialites': forms.TextInput(attrs={
                'placeholder': 'Spécialités'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Description',
                'rows': 4
            }),
            'adresse': forms.TextInput(attrs={
                'placeholder': 'Adresse'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email'
            }),
            'telephone': forms.TextInput(attrs={
                'placeholder': '+221773907069'
            }),
            'annees_experience': forms.NumberInput(attrs={
                'placeholder': 'Années expérience'
            }),
        }
        