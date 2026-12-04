import requests

from django.shortcuts import render
from django.utils.text import slugify
from django.urls import reverse
from urllib.parse import quote


API_URL = 'https://restcountries.com/v3.1'


def get_api_data(endpoint):
    response = requests.get(f'{API_URL}/{endpoint}', timeout=15)
    response.raise_for_status()
    return response.json()


def countries_list(request):
    try:
        countries = get_api_data(
            'all?fields=name,flags,cca3,region,capital'
        )
        countries.sort(key=lambda x: x['name']['common'])
        return render(request, 'countries/countries_list.html', {
            'countries': countries
        })
    except (requests.RequestException, ValueError):
        return render(request, 'countries/countries_list.html', {
            'countries': [],
            'error': 'Не вдалося отримати список країн.'
        })


def country_detail(request, code):
    try:
        country = get_api_data(f'alpha/{code}')

        if isinstance(country, list):
            country = country[0]

        return render(request, 'countries/country_detail.html', {
            'country': country
        })
    except (requests.RequestException, ValueError, IndexError):
        return render(request, 'countries/country_detail.html', {
            'error': 'Країну не знайдено.'
        })


def regions_list(request):
    try:
        countries = get_api_data(
            'all?fields=name,region,cca3'
        )

        regions = sorted({
            country['region']
            for country in countries
            if country.get('region')
        })

        return render(request, 'countries/regions_list.html', {
            'regions': regions
        })
    except (requests.RequestException, ValueError):
        return render(request, 'countries/regions_list.html', {
            'regions': [],
            'error': 'Не вдалося отримати регіони.'
        })


def region_detail(request, region):
    try:
        countries = get_api_data(
            f'region/{quote(region)}'
        )

        countries.sort(key=lambda x: x['name']['common'])

        return render(request, 'countries/region_detail.html', {
            'region': region,
            'countries': countries
        })
    except (requests.RequestException, ValueError):
        return render(request, 'countries/region_detail.html', {
            'region': region,
            'countries': [],
            'error': 'Не вдалося отримати інформацію про регіон.'
        })


def capital_detail(request, capital):
    try:
        countries = get_api_data(
            f'capital/{quote(capital)}'
        )

        return render(request, 'countries/capital_detail.html', {
            'capital': capital,
            'countries': countries
        })
    except (requests.RequestException, ValueError):
        return render(request, 'countries/capital_detail.html', {
            'capital': capital,
            'countries': [],
            'error': 'Інформацію про столицю не знайдено.'
        })


def language_search(request):
    language = request.GET.get('language', '').strip()
    countries = []
    error = None

    if language:
        try:
            countries = get_api_data(
                f'lang/{quote(language)}'
            )
            countries.sort(key=lambda x: x['name']['common'])
        except (requests.RequestException, ValueError):
            error = 'Не вдалося знайти країни за цією мовою.'

    return render(request, 'countries/language_search.html', {
        'countries': countries,
        'language': language,
        'error': error
    })