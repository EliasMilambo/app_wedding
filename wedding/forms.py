from django import forms
from wedding.models import Personnel


class PersonnelForm(forms.ModelForm):
    class Meta:
        model = Personnel
        fields = ['full_name', 'attending', 'accompagning', 'diet']

        widgets = {
            # Champ Texte : Nom complet
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Ex: Tony Leroi',
                'class': 'w-full px-4 py-3.5 rounded-xl bg-[#FBFBFA] border border-gray-200 text-sm text-[#1A3323] font-medium placeholder-gray-400 focus:outline-none focus:border-[#D4AF37] focus:ring-1 focus:ring-[#D4AF37] transition-all'
            }),

            # Choix Radio : Présence (Style de luxe géré dans le CSS du template)
            'attending': forms.RadioSelect(attrs={
                'class': 'inline-flex items-center space-x-2 text-sm font-bold text-[#1A3323] accent-[#1A3323]'
            }),

            # Menu Déroulant : Accompagnants
            'accompagning': forms.Select(attrs={
                'class': 'w-full px-4 py-3.5 rounded-xl bg-[#FBFBFA] border border-gray-200 text-sm text-[#1A3323] font-medium focus:outline-none focus:border-[#D4AF37] transition-all'
            }),

            # Champ Texte : Allergies / Régime
            'diet': forms.TextInput(attrs={
                'placeholder': 'Ex: Végétarien, sans gluten... (Optionnel)',
                'class': 'w-full px-4 py-3.5 rounded-xl bg-[#FBFBFA] border border-gray-200 text-sm text-[#1A3323] font-medium placeholder-gray-400 focus:outline-none focus:border-[#D4AF37] focus:ring-1 focus:ring-[#D4AF37] transition-all'
            }),
        }
