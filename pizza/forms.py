from django import forms
from .models import Pizza     #Model class

#create django form class
#class PizzaForm(forms.Form):               # django form class
    #topping1 = forms.CharField(label="Topping1",max_length=100)
    #topping2 = forms.CharField(label="Topping2", max_length=100)
    #size = forms.ChoiceField(label="size",choices=[("Small","Small"),("Medium","Medium"),("Large","Largr")])

class PizzaForm(forms.ModelForm):     # django model form class, model field --> form
    class Meta:                       # --> class Meta: la model form udaiya information irukkum
        model = Pizza
        fields = ['topping1','topping2','size']
                 # OR
        # labels = {"topping1":"T1","topping2":"T2","size":"S"}      --> ippadiyum tharalam...labels frontend la show agum
        # widgets = {"topping1":forms.PasswordInput}      --> topping1 mattum information hide agi theriyum


class MultiplePizzaForm(forms.Form):        # django normal form class
     number = forms.IntegerField(min_value=2,max_value=10)
