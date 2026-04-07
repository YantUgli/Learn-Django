import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'worldtour.settings')
django.setup()

from asiatouragency.models import Tour

Tour.objects.create(
    origin_country="Indonesia",
    destination_country="Jepang",
    number_of_nights=7,
    price=25500000
)

print("✅ Data Tour berhasil ditambahkan!")