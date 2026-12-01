from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from datetime import date, timedelta
from .forms import CardForm
from .models import Card
from .user_service import UserService
from .product_model import ProductModel


cards = [
    {
        'image': 'main/images/dj.png',
        'title': 'django',
        'text': 'Some quick example text to build on the card title.',
        'button': 'Go somewhere'
    },
    {
        'image': 'main/images/dj2.jpg',
        'title': 'hmmmm',
        'text': 'hmmmmmmmmmmmmmmmm',
        'button': 'Go somewhere'
    },
    {
        'image': 'main/images/dj3.jpg',
        'title': 'human&django',
        'text': 'Someone talking about Django',
        'button': 'Go somewhere'
    }
]


# Головна сторінка
def home(request):
    products = ProductModel.get_all_products()
    db_cards = Card.objects.all().prefetch_related('tags')

    return render(request, 'main/index.html', {
        'products': products,
        'cards': cards,
        'db_cards': db_cards
    })


# Новини міста
def news(request):
    return render(request, 'main/city_section.html', {
        'title': 'Новини міста',
        'heading': 'Останні новини Києва',
        'description': 'Актуальні події та новини столиці України.',
        'items': [
            'У Києві продовжується розвиток міської інфраструктури.',
            'У столиці проводяться роботи з благоустрою парків.',
            'Міські заклади культури організовують нові заходи.',
            'У Києві оновлюють громадські простори.'
        ]
    })


# Керівництво міста
def management(request):
    return render(request, 'main/city_section.html', {
        'title': 'Керівництво міста',
        'heading': 'Керівництво Києва',
        'description': 'Органи управління та керівництво столиці.',
        'items': [
            'Київський міський голова — Віталій Кличко.',
            'Київська міська державна адміністрація.',
            'Київська міська рада.',
            'Районні державні адміністрації міста Києва.'
        ]
    })


# Факти про місто
def facts(request):
    return render(request, 'main/city_section.html', {
        'title': 'Факти про місто',
        'heading': 'Цікаві факти про Київ',
        'description': 'Київ — столиця та одне з найстаріших міст України.',
        'items': [
            'Київ розташований на берегах річки Дніпро.',
            'Місто є столицею України.',
            'Київ вважається одним із найдавніших міст Східної Європи.',
            'Символом Києва є каштан.',
            'У місті знаходиться Києво-Печерська лавра.',
            'Київський метрополітен має три лінії.'
        ]
    })


# Контактні телефони
def contacts(request):
    return render(request, 'main/city_section.html', {
        'title': 'Контактні телефони',
        'heading': 'Міські служби Києва',
        'description': 'Контактні телефони екстрених та міських служб.',
        'items': [
            '101 — Пожежна служба.',
            '102 — Поліція.',
            '103 — Швидка медична допомога.',
            '104 — Аварійна газова служба.',
            '112 — Єдиний номер екстреної допомоги.',
            '15-51 — Контактний центр міста Києва.'
        ]
    })


# Загальна історія міста
def history(request):
    return render(request, 'main/city_section.html', {
        'title': 'Історія Києва',
        'heading': 'Історія міста Києва',
        'description': (
            'Київ — одне з найстаріших міст Східної Європи. '
            'За легендою, його заснували три брати Кий, Щек, Хорив '
            'та їхня сестра Либідь. '
            'Місто стало важливим політичним, економічним '
            'і культурним центром Київської Русі. '
            'Сьогодні Київ є столицею незалежної України.'
        ),
        'items': [
            'V–VI століття — період раннього розвитку поселення.',
            '882 рік — Київ став центром Русі за князя Олега.',
            '988 рік — хрещення Русі князем Володимиром.',
            '1240 рік — монгольська навала на Київ.',
            '1991 рік — Київ став столицею незалежної України.'
        ]
    })


# Відомі мешканці міста
def history_people(request):
    return render(request, 'main/city_section.html', {
        'title': 'Відомі мешканці',
        'heading': 'Відомі люди Києва',
        'description': 'Відомі особистості, життя яких пов’язане з Києвом.',
        'items': [
            'Тарас Шевченко — український поет і художник.',
            'Михайло Грушевський — український історик та державний діяч.',
            'Леся Українка — українська письменниця.',
            'Микола Лисенко — український композитор.',
            'Олександр Довженко — український кінорежисер.'
        ]
    })


# Історичні фотографії
def history_photos(request):
    return render(request, 'main/history_photos.html')


# Сторінка конкретного товару
def product_detail(request, product_id):
    product = ProductModel.get_product_by_id(product_id)

    if product is None:
        return render(request, 'main/not_found.html')

    return render(request, 'main/product_detail.html', {
        'product': product
    })


# Про нас
def about(request):
    return render(request, 'main/about.html')


# Пошук карток
def search(request):
    title = request.GET.get('title', '').strip()

    for card in cards:
        if card['title'].lower() == title.lower():
            return render(request, 'main/search.html', {
                'card': card
            })

    return render(request, 'main/not_found.html')


# Реєстрація
def register(request):
    if request.method == 'GET':
        return render(request, 'main/register.html')

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )


# Отримання даних реєстрації
@require_POST
def register_data(request):
    try:
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        avatar = request.FILES.get('avatar')

        if not name or not email or not phone:
            return JsonResponse({
                'success': False,
                'message': 'Заповніть усі обов’язкові поля'
            }, status=400)

        if UserService.get_all_users().filter(email=email).exists():
            return JsonResponse({
                'success': False,
                'message': 'Користувач із таким email вже існує'
            }, status=400)

        user = UserService.create_user(
            name=name,
            email=email,
            phone=phone,
            avatar=avatar
        )

        return JsonResponse({
            'success': True,
            'message': 'Реєстрація успішна!',
            'user_id': user.id
        })

    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


# Створення картки
def create_card(request):
    if request.method == 'POST':
        form = CardForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CardForm()

    return render(request, 'main/create_card.html', {
        'form': form
    })
# Завдання 1. Вхід на сайт

def login_view(request):
    message = ''
    access_level = ''

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        users = {
            'admin': {
                'password': 'admin123',
                'role': 'Адміністратор'
            },
            'user': {
                'password': 'user123',
                'role': 'Користувач'
            }
        }

        account = users.get(username)

        if account and account['password'] == password:
            message = f'Вітаємо, {username}!'
            access_level = account['role']
        else:
            message = 'Неправильний логін або пароль.'

    return render(request, 'main/login.html', {
        'message': message,
        'access_level': access_level
    })


# Завдання 2. Калькулятор трьох чисел

def calculator(request):
    result = None
    error = ''

    if request.method == 'POST':
        try:
            numbers = [
                float(request.POST.get('number1')),
                float(request.POST.get('number2')),
                float(request.POST.get('number3'))
            ]

            operation = request.POST.get('operation')

            if operation == 'min':
                result = min(numbers)

            elif operation == 'max':
                result = max(numbers)

            elif operation == 'average':
                result = sum(numbers) / 3

            else:
                error = 'Оберіть операцію.'

        except (ValueError, TypeError):
            error = 'Введіть три правильні числа.'

    return render(request, 'main/calculator.html', {
        'result': result,
        'error': error
    })


# Завдання 3. Реєстрація в інтернет-магазині

def shop_registration(request):
    data = None

    if request.method == 'POST':
        data = {
            'first_name': request.POST.get('first_name', '').strip(),
            'last_name': request.POST.get('last_name', '').strip(),
            'age': request.POST.get('age', ''),
            'email': request.POST.get('email', '').strip(),
            'gender': request.POST.get('gender', ''),
            'address': request.POST.get('address', '').strip(),
            'newsletter': request.POST.get('newsletter') == 'on'
        }

        if not all([
            data['first_name'],
            data['last_name'],
            data['age'],
            data['email'],
            data['gender'],
            data['address']
        ]):
            data = None

    return render(request, 'main/shop_registration.html', {
        'data': data
    })


# Завдання 4. День програміста

def programmer_day(request):
    result = None
    error = ''

    if request.method == 'POST':
        try:
            year = int(request.POST.get('year'))

            if year < 1 or year > 9999:
                raise ValueError

            first_day = date(year, 1, 1)
            programmer_date = first_day + timedelta(days=255)

            weekdays = [
                'понеділок',
                'вівторок',
                'середа',
                'четвер',
                'п’ятниця',
                'субота',
                'неділя'
            ]

            months = [
                'січня', 'лютого', 'березня',
                'квітня', 'травня', 'червня',
                'липня', 'серпня', 'вересня',
                'жовтня', 'листопада', 'грудня'
            ]

            result = (
                f"{programmer_date.day} "
                f"{months[programmer_date.month - 1]} "
                f"({weekdays[programmer_date.weekday()]})"
            )

        except (ValueError, TypeError):
            error = 'Введіть правильний рік від 1 до 9999.'

    return render(request, 'main/programmer_day.html', {
        'result': result,
        'error': error
    })