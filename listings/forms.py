from django import forms
from listings.models import Band



class BandForm(forms.ModelForm):
    class Meta:
        model = Band
        fields = '__all__'
    



class ContactForm(forms.Form):
    name = forms.fields.CharField( max_length=100, required=False)
    email = forms.fields.EmailField()
    message = forms.fields.CharField(max_length=200)