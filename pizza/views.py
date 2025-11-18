from django.shortcuts import render
from .forms import PizzaForm,MultiplePizzaForm     # form class
from .models import Pizza,Size
from django.forms import formset_factory

# Create your views here.
def homepage(request):
    return render(request,'pizza/home.html')

def order(request):
    multiple_pizza_form = MultiplePizzaForm()    # empty form
    if request.method == "POST":
        filled_form = PizzaForm(request.POST)     #  PizzaForm - form class
        if filled_form.is_valid():
            #size_obj = Size.objects.get(title = filled_form.cleaned_data['size'])
            #obj = Pizza(topping1 = filled_form.cleaned_data['topping1'],
                  #topping2 = filled_form.cleaned_data['topping2'],
                  #size = size_obj)
            #obj.save()       # save to database la store agum

            filled_form.save()
            note = "Thanks your order for %s, %s, %s has been placed successfully..." % (
                filled_form.cleaned_data['topping1'],
                filled_form.cleaned_data['topping2'],
                filled_form.cleaned_data['size'])      # Pizza - model class

        else:
            note = "Sorry...order not placed...Please try again..."

        new_form = PizzaForm()          # empty/new form
        return render(request, 'pizza/order.html', {"pizzaform": new_form,
                                                                        "note": note,
                                                                        "multiple_pizza_form" : multiple_pizza_form })
    else:
     form = PizzaForm()       #empty/new form
     return render(request,'pizza/order.html',{"pizzaform" : form,
                                                                    "multiple_pizza_form" : multiple_pizza_form})

def pizzas(request):
    no_of_pizzas = 2      # initialize
    if request.method == "GET":
        filled_multiple_pizza_form = MultiplePizzaForm(request.GET)
        if filled_multiple_pizza_form.is_valid():
            no_of_pizzas = filled_multiple_pizza_form.cleaned_data["number"]
    print(no_of_pizzas)
    PizzaFormset = formset_factory(PizzaForm,extra=no_of_pizzas) #function --> return formset class
    formset = PizzaFormset()     # empty form

    if request.method == "POST":
        filled_formset = PizzaFormset(request.POST)
        if filled_formset.is_valid():
            for form in filled_formset:
                form.save()
            note = "Thanks your order has been placed successfully"
        else:
            note = "Sorry,order not placed Please try again"
        return render(request, 'pizza/pizzas.html', {"submitted":True,"note":note})

    return render(request,'pizza/pizzas.html',{"formset":formset})