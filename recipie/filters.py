import django_filters
from .models import Recipe, Ingredient

class RecipeFilter(django_filters.FilterSet):
    ingredients = django_filters.ModelMultipleChoiceFilter(
        field_name='recipeingredient__ingredient',
        queryset=Ingredient.objects.all(),
        conjoined=True  # zmień na False, jeśli ma być zawierające
    )

    class Meta:
        model = Recipe
        fields = ['category', 'ingredients']
