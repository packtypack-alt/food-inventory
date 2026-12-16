from django import forms
from .models import StockCount


class StockCountForm(forms.ModelForm):

    class Meta():
        model = StockCount
        fields = ['product', 'location', 'quantity']