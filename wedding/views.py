from django.contrib import messages
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Case, When, IntegerField
from django.shortcuts import render, redirect
from wedding.models import Personnel
from wedding.forms import PersonnelForm

# from wedding.models import Guest

User = get_user_model()

def index(request):
    return render(request, 'wedding/index.html')

'''
    Welcome page
'''
def welcome(request):
    if request.method == 'POST':
        form = PersonnelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre message a été envoyé avec succès, Merci !')
            return redirect('wedding:welcome')
    else:
        form = PersonnelForm()
    return render(request, 'wedding/welcome.html', {'form': form})

'''
    Login page
'''

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_login = authenticate(request, username=username, password=password)
        if user_login is not None:
            login(request , user_login)
            return redirect('wedding:dashboard')
        else:
            messages.info(request, 'Username or password is incorrect')
    return render(request, 'wedding/login.html')

'''
    Dashboard page
'''
@login_required
def dashboard(request):
    # 1. On récupère tous les inscrits pour alimenter le tableau
    personnels = Personnel.objects.all()

    # 2. Compteurs de base ultra-rapides
    presents_count = Personnel.objects.filter(attending="Je viens").count()
    declines_count = Personnel.objects.filter(attending="Je décline").count()

    # 3. CALCUL DU TOTAL DES CHAISES (Convertit tes textes Choices en vrais chiffres)
    # On fait la somme de (1 place pour l'invité + X places pour ses accompagnants)
    # uniquement pour ceux qui ont répondu "Je viens".
    accompagnants_sum = Personnel.objects.filter(attending="Je viens").aggregate(
        total=Sum(
            Case(
                When(accompagning='+1 personne', then=1),
                When(accompagning='+2 personnes', then=2),
                When(accompagning='+3 personnes', then=3),
                default=0,
                output_field=IntegerField(),
            )
        )
    )['total'] or 0  # Si personne n'est inscrit, évite de renvoyer None et met 0

    # Le nombre total de chaises = les invités présents + leurs accompagnants
    total_seats = presents_count + accompagnants_sum

    # 4. Envoi du contexte complet au Dashboard
    context = {
        'personnels': personnels,
        'presents_count': presents_count,
        'declines_count': declines_count,
        'total_seats': total_seats,  # Cette variable va maintenant s'afficher dans ta carte Or !
    }

    return render(request, 'wedding/back_layout/dashboard.html', context)
'''
    Logout page
'''
def logout_user(request):
    logout(request)
    return redirect('wedding:login_user')

'''
    page_not_found
'''
def page_not_found(request, exception):
    return render(request, 'wedding/404.html', status=404)