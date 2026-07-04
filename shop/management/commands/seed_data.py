from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from shop.models import Product


SAMPLE_PRODUCTS = [
    ('Wireless Headphones', 'Bluetooth headphones with noise cancellation.', 79.99, 25),
    ('Smart Watch', 'Fitness tracker with heart rate monitor.', 149.99, 15),
    ('Cotton T-Shirt', 'Comfortable everyday cotton t-shirt.', 19.99, 100),
    ('Denim Jeans', 'Classic blue denim jeans.', 49.99, 60),
    ('Coffee Mug', 'Ceramic mug for hot beverages.', 12.99, 50),
    ('Desk Lamp', 'LED desk lamp with adjustable brightness.', 34.99, 20),
    ('Programming Book', 'Learn Python programming from scratch.', 44.99, 30),
    ('Yoga Mat', 'Non-slip mat for exercise and yoga.', 32.99, 35),
]


class Command(BaseCommand):
    help = 'Add sample products and an admin user to the database'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123',
            )
            self.stdout.write(self.style.SUCCESS('Created admin user: admin / admin123'))
        else:
            self.stdout.write('Admin user already exists.')

        created = 0
        for name, description, price, stock in SAMPLE_PRODUCTS:
            _, was_created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'description': description,
                    'price': price,
                    'stock': stock,
                },
            )
            if was_created:
                created += 1

        self.stdout.write(self.style.SUCCESS(
            f'Done! {Product.objects.count()} products in database ({created} new).'
        ))
