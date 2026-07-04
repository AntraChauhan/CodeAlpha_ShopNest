import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from cart.models import Cart
from .models import Order, OrderItem
from .forms import CheckoutForm


def create_order_number():
    return f"ORD-{uuid.uuid4().hex[:8].upper()}"


@login_required
def checkout(request):
    """Handles customer checkout and securely creates a new order."""
    try:
        cart = request.user.cart
    except Cart.DoesNotExist:
        messages.warning(request, 'Your cart is empty.')
        return redirect('shop:product_list')

    items = cart.items.select_related('product')
    if not items.exists():
        messages.warning(request, 'Your shopping cart is currently empty.')
        return redirect('cart:cart_detail')

    initial = {
        'full_name': request.user.username,
        'email': request.user.email,
    }

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user,
                    order_number=create_order_number(),
                    full_name=form.cleaned_data['full_name'],
                    email=form.cleaned_data['email'],
                    address=form.cleaned_data['address'],
                    total_amount=cart.subtotal,
                )

                for item in items:
                    product = item.product
                    product.stock -= item.quantity
                    product.save()

                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=product.name,
                        price=product.price,
                        quantity=item.quantity,
                    )

                items.delete()

            messages.success(
    request,
    f'Thank you for shopping with ShopNest! Your order ({order.order_number}) has been placed successfully.'
)
            return redirect('orders:order_confirmation', order_number=order.order_number)
    else:
        form = CheckoutForm(initial=initial)

    return render(request, 'orders/checkout.html', {
        'form': form,
        'cart': cart,
        'items': items,
    })


@login_required
def order_confirmation(request, order_number):
    """Displays the order confirmation page after a successful purchase."""

    order = get_object_or_404(
        Order,
        order_number=order_number,
        user=request.user
    )

    return render(
        request,
        "orders/order_confirmation.html",
        {"order": order},
    )