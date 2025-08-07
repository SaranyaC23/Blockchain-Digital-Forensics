# forms.py
from django import forms
from .models import Newsletter, WhatWeDo
from .models import OfferingItem

class SearchForm(forms.Form):
    q = forms.CharField(label='', widget=forms.TextInput(attrs={
        'placeholder': 'Search Product, Category, Brand',
        'class': 'form-control'
    }))

class NewsletterForm(forms.ModelForm):
    class Meta:
        model = Newsletter
        fields = ['email']
        widgets = {
            'email': forms.EmailInput(attrs={
                'placeholder': 'Your Email',
                'required': True
            })
        }


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

class WhatWeDoForm(forms.ModelForm):
    class Meta:
        model = WhatWeDo
        fields = ['title', 'icon', 'description']

class OfferingItemForm(forms.ModelForm):
    class Meta:
        model = OfferingItem
        fields = ['title', 'description']
