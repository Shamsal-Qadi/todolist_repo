from django.shortcuts import render
from django import forms

list = ["play", "cook"]

class TaskForm(forms.Form):
    new_task = forms.CharField(label="Add Item")

def display(request):
    return render(request, "welcome/display.html", {
        "tasks": list
    })
def add(request):
    if request.method == "POST":
        myform = TaskForm(request.POST)
        if myform.is_valid():
            new_task = myform.changed_data["newtask"]
            list.append(new_task)

        return render(request,"welcome./add.html",{
            "form": myform
        })
    
    return render(request, "welcome/add.html", {
        "form": TaskForm()
    })
