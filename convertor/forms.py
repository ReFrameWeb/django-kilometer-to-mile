from django import forms

class kms(forms.Form):
    kms = forms.FloatField(
        widget=forms.NumberInput(attrs={'placeholder': 'how meny KMs do you want to convert ?', 'class': 'form-control'}),
    )