from django.urls import path
from .views import (
    dashboard, CategoryRecipeListView,
    RecipeCreateView, RecipeUpdateView, RecipeDeleteView,
)

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('category/<int:category_id>/', CategoryRecipeListView.as_view(), name='category_recipes'),
    path('recipe/add/', RecipeCreateView.as_view(), name='recipe_add'),
    path('recipe/<int:pk>/edit/', RecipeUpdateView.as_view(), name='recipe_edit'),
    path('recipe/<int:pk>/delete/', RecipeDeleteView.as_view(), name='recipe_delete'),
]

