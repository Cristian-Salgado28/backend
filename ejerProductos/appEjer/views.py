from django.shortcuts import render
from appEjer.models import Employee

def index(request):
    empleados = Employee.objects.all()
    return render(request, 'index.html', {'empleados': empleados}) 


def electronica(request):
    data = {
        'titulo':'Electrónica',
        'producto1':'Mac',
        'producto2':'Iphone 12',
        'producto3':'Nintendo Switch 2'
    }
    return render(request,'productos.html',data)

def juguetes(request):
    data = {
        'titulo':'Juguetería',
        'producto1':'Pelota',
        'producto2':'Bobba Fett',
        'producto3':'Lego Star Wars'
    }
    return render(request,'productos.html',data)




# Create your views here.
def employeeData(request):
    empleados = Employee.objects.all()
    data = {'empleados': empleados}
    return render(request, 'index.html', data)
