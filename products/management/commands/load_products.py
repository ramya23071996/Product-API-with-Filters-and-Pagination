# products/management/commands/load_products.py
import json
from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    help = 'Load products from products.json'

    def handle(self, *args, **kwargs):
        with open('products.json') as f:
            data = json.load(f)
        for item in data:
            Product.objects.create(**item)
        self.stdout.write(self.style.SUCCESS('Products loaded successfully!'))