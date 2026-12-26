
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.views.decorators.csrf import ensure_csrf_cookie

from shop.models import Product
import json
import re


@ensure_csrf_cookie
def chat_page(request):
    return render(request, 'ai_assistant/chat.html')


@require_POST
def ask_ai(request):
    try:
        data = json.loads(request.body)
        message = data.get('message', '').strip()

        if not message:
            return JsonResponse({
                'success': False,
                'reply': 'Please enter your shopping requirement.'
            }, status=400)

        products = Product.objects.filter(stock__gt=0)

        # Find budget in the message
        budget_match = re.search(
            r'(?:under|below|within|budget)\s*₹?\s*(\d+)',
            message.lower()
        )

        if budget_match:
            budget = float(budget_match.group(1))
            products = products.filter(price__lte=budget)

        # Search product name, brand and category
        words = message.lower().split()

        search_words = [
            word for word in words
            if word not in [
                'under', 'below', 'within', 'budget',
                'suggest', 'recommend', 'show', 'me',
                'a', 'an', 'the', 'for', 'products',
                'product', 'please'
            ] and not word.isdigit()
        ]

        if search_words:
            search_filter = Q()

            for word in search_words:
                search_filter |= (
                    Q(name__icontains=word) |
                    Q(brand__icontains=word) |
                    Q(category__icontains=word) |
                    Q(description__icontains=word)
                )

            products = products.filter(search_filter)

        products = products.distinct()[:5]

        if products.exists():
            product_list = []

            for product in products:
                product_list.append({
                    'name': product.name,
                    'brand': product.brand,
                    'price': str(product.price),
                    'category': product.category,
                    'stock': product.stock
                })

            reply = "Here are some products for you!"

        else:
            product_list = []
            reply = "Sorry, no matching products found. Try another search."

        return JsonResponse({
            'success': True,
            'reply': reply,
            'products': product_list
        })

    except (json.JSONDecodeError, ValueError):
        return JsonResponse({
            'success': False,
            'reply': 'Please enter a valid message.'
        }, status=400)
