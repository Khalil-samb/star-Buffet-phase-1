from django.shortcuts import render, redirect
from django.http import HttpResponse
from .form import TraiteurForm
from .models import Traiteur
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


from django.shortcuts import render, get_object_or_404




# def liste_traiteurs(request):
#     les_traiteurs = Traiteur.objects.all()
#     context = {
#         'traiteur': les_traiteurs
#     }
#     return render(request, 'traiteurs.html', context)

def Contact_traiteurs(request):
    success_msg = None
    if request.method == 'POST':
        form = TraiteurForm(request.POST)
        if form.is_valid():
            form.save()
            success_msg = "Votre message est envoyer avec succée !!"
            form = TraiteurForm()
    
    else:
        form = TraiteurForm()
        
    context = {
        'form':form,
        'success_msg': success_msg
    }
    return render (request, 'contact_traiteurs.html', context)


def accueil(request):
    return render (request, 'accueil.html')

def liste_traiteurs(request):
    traiteurs = Traiteur.objects.all()
    print("======= TRAITEURS =======", traiteurs.count())
    context = {
        'traiteurs': traiteurs
    }
    return render (request, 'liste_traiteurs.html', context )

def profil_traiteur(request, pk):
    traiteur = get_object_or_404(Traiteur, pk=pk)
    context = {'traiteurs': traiteur}
    return render(request, 'profil_traiteur.html', context)

def connexion(request):
    erreur = None
    if request.method == 'POST':
        email = request.POST.get('Email')
        mot_de_passe = request.POST.get('mot_de_passe')
        
        # Django auth utilise username, pas email
        user = authenticate(request, username=email, password=mot_de_passe)
        
        if user is not None:
            login(request, user)
            return redirect('accueil')  # redirige vers accueil après connexion
        else:
            erreur = "Email ou mot de passe incorrect"
    
    context = {'erreur': erreur}
    return render(request, 'authentification.html', context)

def deconnexion(request):
    logout(request)
    return redirect('connexion')


def inscription(request):
    return(request, 'inscription.html')



    
