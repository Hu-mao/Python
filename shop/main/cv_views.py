from django.shortcuts import render


def cv_home(request):
    context = {
        'first_name': 'Ілля',
        'last_name': 'Спірідонов',
        'city': 'Україна',
        'email': 'your_email@example.com',
        'phone': '+380 XX XXX XX XX',

        'photo': 'https://placehold.co/400x400?text=My+Photo',

        'about': (
            'Я студент, який цікавиться програмуванням '
            'та розробкою вебзастосунків. '
            'Постійно вдосконалюю свої знання та навички.'
        ),

        'qualities': [
            'Відповідальність',
            'Комунікабельність',
            'Уважність до деталей',
            'Бажання навчатися',
            'Аналітичне мислення',
        ],

        'goal': (
            'Розвиватися у сфері програмної інженерії, '
            'отримувати практичний досвід та працювати '
            'над реальними програмними проєктами.'
        ),

        'education': {
            'institution': 'Київський авіаційний інститут (КАІ)',
            'specialty': 'Програмна інженерія',
            'years': '2025 – дотепер',
        },

        'programming_languages': [
            'Python',
            'C#',
            'JavaScript',
            'HTML',
            'CSS',
        ],

        'technologies': [
            'Django',
            'ASP.NET Core',
            'React',
            'Bootstrap',
            'Git',
            'MySQL',
        ],

        'foreign_languages': [
            'Українська — рідна',
            'Англійська — базовий рівень',
        ],

        'projects': [
            {
                'title': 'Інтернет-магазин',
                'description': (
                    'Розробка вебзастосунку інтернет-магазину '
                    'з можливістю перегляду товарів, '
                    'реєстрації користувачів та роботи з категоріями.'
                ),
                'technologies': 'ASP.NET Core, React, TypeScript, MySQL',
            },
            {
                'title': 'Django Web Application',
                'description': (
                    'Створення вебзастосунку з формами, '
                    'моделями, реєстрацією користувачів '
                    'та обробкою HTTP-запитів.'
                ),
                'technologies': 'Python, Django, HTML, Bootstrap',
            },
            {
                'title': 'React Application',
                'description': (
                    'Розробка компонентного інтерфейсу '
                    'з використанням React та управлінням станом.'
                ),
                'technologies': 'React, TypeScript, CSS',
            },
        ],
    }

    return render(request, 'cv/index.html', context)