from django import forms
from .models import Employe

class EmployeForm(forms.ModelForm):
    
    class Meta:
        model = Employe
        fields = ["name", "email", "poste", "salaire"]
        widgets = {
            'name': forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Nom'
            }),
            'email': forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Email'
            }),
            'poste': forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Poste'
            }),
            'salaire': forms.TextInput(attrs= {
                'class': 'input w-full',
                'placeholder': 'Salaire'
            })
        }