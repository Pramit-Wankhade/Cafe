from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ["item_name", "price", "type"]
        widgets = {
            "item_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter item name",
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter price",
                "min": "0",
                "step": "0.01",
            }),
            "type": forms.Select(attrs={"class": "form-select"}),
        }
