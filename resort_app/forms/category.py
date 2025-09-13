from django import forms
from ..models import Category

#Creating a form
class Category(forms.ModelForm):
    #create meta class
    class Meta:
        #specify model to be used
        model = Category
        #specify fields to be used
        fields = [
            "title",
            "description",
        ]

