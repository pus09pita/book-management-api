import django_filters
from .models import Book


class BookFilter(django_filters.FilterSet):
    # Case-insensitive "contains" match so ?category=programming also matches "Programming"
    category = django_filters.CharFilter(field_name='category', lookup_expr='icontains')
    author = django_filters.CharFilter(field_name='author', lookup_expr='icontains')

    class Meta:
        model = Book
        fields = ['category', 'author']
