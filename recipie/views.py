from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, UpdateView, DeleteView
from .models import Category, Recipe
from .filters import RecipeFilter
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from .forms import RecipeForm
from django.urls import reverse_lazy
from django.http import Http404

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
        form = RecipeForm()
        return render(request, 'recipie/recipe_form.html', {'form': form})

    def post(self, request):
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            return redirect('category_recipes', category_id=recipe.category.id)
        return render(request, 'recipie/recipe_form.html', {'form': form})
    
    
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