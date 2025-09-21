from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, UpdateView, DeleteView
from .models import Category, Ingredient, Recipe, RecipeIngredient, Unit
from .filters import RecipeFilter
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from .forms import RecipeForm, RecipeIngredientFormSet
from django.urls import reverse_lazy
from django.http import Http404
from django.forms import formset_factory

@login_required
def dashboard(request):
    categories = Category.objects.all()
    saved_recipes = getattr(request.user, 'profile', None)
    saved_recipes = saved_recipes.saved_recipes.all() if saved_recipes else []
    return render(request, 'dashboard.html', {
        'categories': categories,
        'saved_recipes': saved_recipes,
    })

class CategoryRecipeListView(LoginRequiredMixin, ListView):
    template_name = 'category_recipes.html'
    context_object_name = 'recipes'

    def get_queryset(self):
        category_id = self.kwargs.get('category_id')
        qs = Recipe.objects.filter(category_id=category_id).order_by('-created_at')
        filters = RecipeFilter(self.request.GET, queryset=qs)
        return filters.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = get_object_or_404(Category, id=self.kwargs['category_id'])
        context['category'] = category
        context['filter'] = RecipeFilter(self.request.GET, queryset=self.get_queryset())
        return context

class RecipeCreateView(LoginRequiredMixin, View):
    def get(self, request):
        recipe_form = RecipeForm()
        ingredient_formset = RecipeIngredientFormSet()
        ingredients = Ingredient.objects.all()
        units = Unit.objects.all()
        return render(request, 'recipie/recipe_form.html', {
            'recipe_form': recipe_form,
            'ingredient_formset': ingredient_formset,
            'ingredients': ingredients,
            'units': units,
        })

    def post(self, request):
        recipe_form = RecipeForm(request.POST, request.FILES)
        ingredient_formset = RecipeIngredientFormSet(request.POST)
        if recipe_form.is_valid() and ingredient_formset.is_valid():
            recipe = recipe_form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            for form in ingredient_formset:
                ing_name = form.cleaned_data.get('ingredient')
                qty = form.cleaned_data.get('quantity')
                unit_name = form.cleaned_data.get('unit')

                if ing_name and qty is not None and unit_name:
                    ingredient, _ = Ingredient.objects.get_or_create(name=ing_name)
                    unit, _ = Unit.objects.get_or_create(name=unit_name)
                    RecipeIngredient.objects.create(
                        recipe=recipe,
                        ingredient=ingredient,
                        quantity=qty,
                        unit=unit
                    )
            return redirect('category_recipes', category_id=recipe.category.id)
        # Na wypadek walidacji musisz przekazać jeszcze raz ingredients/units:
        ingredients = Ingredient.objects.all()
        units = Unit.objects.all()
        return render(request, 'recipie/recipe_form.html', {
            'recipe_form': recipe_form,
            'ingredient_formset': ingredient_formset,
            'ingredients': ingredients,
            'units': units,
        })
    
class RecipeUpdateView(LoginRequiredMixin, UpdateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'recipie/recipe_form.html'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.author != self.request.user:
            raise Http404("Nie masz uprawnień")
        return obj

class RecipeDeleteView(LoginRequiredMixin, DeleteView):
    model = Recipe
    template_name = 'recipie/recipe_confirm_delete.html'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.author != self.request.user:
            raise Http404("Nie masz uprawnień")
        return obj
    

@login_required
def dashboard(request):
    categories = Category.objects.all()
    return render(request, 'dashboard.html', {'categories': categories})

