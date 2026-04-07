from django.db import models

# Create your models here.
class Tour(models.Model):

    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField()
    price = models.IntegerField()

    # this string represntations (special method from python)
    def __str__(self):
        return f"id:{self.id} → {self.origin_country} → {self.destination_country} | {self.number_of_nights} malam | Rp {self.price:,}"