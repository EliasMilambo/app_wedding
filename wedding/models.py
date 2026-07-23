from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class Account(AbstractUser):
    pass

# Définition des choix possibles
# ATTENDANCE_CHOICES = [
#     ('oui', 'Oui, j\'accepte avec plaisir'),
#     ('non', 'Non, je décline avec regret'),
# ]
#
# TICKET_CHOICES = [
#     ('Couple', 'Couple'),
#     ('Single', 'Single'),
# ]
# CATEGORY_CHOICES = [
#     ('Famille', 'Famille'),
#     ('Ami(e)', 'Ami(e)'),
#     ('Collegue', 'Collegue'),
# ]
# class Guest(models.Model):
#     name = models.CharField(max_length=200, null=False, blank=False, help_text='Nom d\'invité')
#     # Identifiant unique pour le QR Code (évite la triche)
#     token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
#     categorie = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default=None, help_text='Categorie de l\'invité')
#     is_attending = models.CharField(
#         max_length=3,
#         choices=ATTENDANCE_CHOICES,
#         default=None,
#         null=True,  # Permet de ne rien présélectionner avant la réponse de l'invité
#         help_text="Confirmation de présence"
#     )
#     seat_table = models.CharField(max_length=50, blank=True, null=True, help_text='table')
#     ticket = models.CharField(max_length=10, choices=TICKET_CHOICES, default=None, help_text='Billet d\'invité')
#     your_favorite_songs = models.CharField(max_length=100, null=True, blank=True, help_text='Musique favorit')
#     children_attending = models.TextField( blank=True, null=True, help_text='Veuillez indiquer les noms et les âges.')
#     # Champ pour sauvegarder l'image du QR code
#     qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     class Meta:
#         ordering = ['-created_at']
#
#     def __str__(self):
#         return self.name

ATTENDING_CHOICES = [
    ('Je viens', 'Je viens'),
    ('Je décline', 'Je décline'),
]
ACCOMPAGNING_CHOICES = [
    ('Seul(e)', 'Seul(e)'),
    ('+1 personne', '+1 personne'),
    ('+2 personnes', '+2 personnes'),
    ('+3 personnes', '+3 personnes'),
]
class Personnel(models.Model):
    full_name = models.CharField(max_length=200, blank=False, null=False, help_text="Votre nom complet")
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    attending = models.CharField(choices=ATTENDING_CHOICES, max_length=200, blank=False, null=False)
    accompagning = models.CharField(choices=ACCOMPAGNING_CHOICES, max_length=200, blank=True, null=True)
    diet = models.CharField(max_length=200, blank=True, null=True, help_text="Régime alimentaire")
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Personnels'

    def __str__(self):
        return self.full_name
