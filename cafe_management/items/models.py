from django.db import models

class Type(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Item(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    type = models.ForeignKey(Type, on_delete=models.PROTECT, related_name="items")

    def __str__(self):
        return self.item_name
