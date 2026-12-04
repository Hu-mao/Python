from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from .models import Book, Reader


@login_required
@permission_required('library.view_book', raise_exception=True)
def book_list(request):
    mode = request.GET.get('mode', 'all')

    books = Book.objects.all()

    if mode == 'available':
        from django.db.models import Exists, OuterRef

        active_loans = reader_loans = Book.objects.filter(
            pk=OuterRef('pk'),
            loans__return_date__isnull=True
        )

        books = books.annotate(
            has_active_loan=Exists(active_loans)
        ).filter(has_active_loan=False)

    books = books.distinct()

    return render(request, 'library/book_list.html', {
        'books': books,
        'mode': mode
    })


@login_required
@permission_required('library.view_book', raise_exception=True)
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    return render(request, 'library/book_detail.html', {
        'book': book
    })


@login_required
@user_passes_test(lambda user: user.is_staff)
def reader_list(request):
    readers = Reader.objects.all()

    return render(request, 'library/reader_list.html', {
        'readers': readers
    })


@login_required
@user_passes_test(lambda user: user.is_staff)
def reader_detail(request, pk):
    reader = get_object_or_404(Reader, pk=pk)

    loans = reader.loans.select_related('book')

    return render(request, 'library/reader_detail.html', {
        'reader': reader,
        'loans': loans
    })