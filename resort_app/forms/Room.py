from django import forms
from ..models import Room

#Creating a form
class Room(forms.ModelForm):
    #create meta class
    class Meta:
        #specify model to be used
        model = Room
        #specify fields to be used
        fields = [
            "rno",
            "rtype",
            "rprice",
        ]