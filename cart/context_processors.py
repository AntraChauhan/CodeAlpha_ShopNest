def cart_item_count(request):
    count = 0
    if request.user.is_authenticated:
        from .models import Cart
        try:
            count = request.user.cart.total_items
        except Cart.DoesNotExist:
            pass
    return {'cart_count': count}
