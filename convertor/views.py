from django.shortcuts import render, redirect
from . import forms

def convertor(request):
    context = {
        'kms': forms.kms,
    }

    return render(request, "convertor/index.html", context)

def result(request):
    myKms = forms.kms(request.POST or None)
    print(myKms)
    _kms = myKms.cleaned_data.get('kms')
    print(_kms)
    miles = _kms / 1.60934
    milesRound = round(miles, 3)

    result = f'{_kms} KM is {miles} mile and round 3 is {milesRound}'

    context = {
        'result': result
    }
    return render(request, 'convertor/result.html', context)
