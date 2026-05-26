from django.shortcuts import render

BASE_CONTEXT = {
    'company_name': 'Pragati Udyog',
}


def render_page(request, template_name, active_page, extra_context=None):
    context = BASE_CONTEXT.copy()
    context['active_page'] = active_page
    if extra_context:
        context.update(extra_context)
    return render(request, template_name, context)


def home(request):
    return render_page(request, 'pragatiudyog/index.html', 'home', {
        'hero_title': 'Rubber & Polyethylene Manufacturing in Bawal',
        'hero_description': 'Pragati Udyog supplies automotive and household rubber components alongside polyethylene products from our Bawal manufacturing plant.',
        'hero_statements': [
            {'label': 'Bawal Plant', 'value': 'Strategic northern India location'},
            {'label': 'Automotive & Household', 'value': 'Rubber seals, hoses, mats and polyethylene films'},
            {'label': 'Custom Production', 'value': 'High-volume manufacturing with precision quality control'},
        ],
    })


def about(request):
    return render_page(request, 'pragatiudyog/about.html', 'about')


def products(request):
    return render_page(request, 'pragatiudyog/products.html', 'products')


def location(request):
    return render_page(request, 'pragatiudyog/location.html', 'location')


def contact(request):
    return render_page(request, 'pragatiudyog/contact.html', 'contact')
