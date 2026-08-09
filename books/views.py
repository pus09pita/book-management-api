from rest_framework import viewsets

from .filters import BookFilter
from .models import Book
from .serializers import BookSerializer


class BookViewSet(viewsets.ModelViewSet):
    """
    Provides GET (list/retrieve), POST, PUT/PATCH, DELETE for /books/ and /books/<id>/.

    Permissions: read is open to everyone; write actions require a valid JWT
    (enforced globally via DEFAULT_PERMISSION_CLASSES = IsAuthenticatedOrReadOnly).

    Filtering:  /books/?category=Programming&author=Smith
    Searching:  /books/?search=Python           (matches title or author)
    Ordering:   /books/?ordering=price           /books/?ordering=-price
    Pagination: built in, 5 per page (see settings.PAGE_SIZE)
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    filterset_class = BookFilter
    search_fields = ['title', 'author']
    ordering_fields = ['title', 'price', 'published_date']
    ordering = ['title']  # default order if no ?ordering= param is given
