from django import forms
from .models import Recipe

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'category', 'description', 'instructions', 'image']

class RecipeIngredientForm(forms.Form):
    ingredient = forms.CharField(label='Składnik')
    quantity = forms.FloatField(label='Ilość')
    unit = forms.CharField(label='Jednostka miary')
    
from django.forms import formset_factory
RecipeIngredientFormSet = formset_factory(RecipeIngredientForm, extra=1)