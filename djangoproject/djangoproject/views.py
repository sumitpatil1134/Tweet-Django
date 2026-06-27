from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

def home(request):
    return render(request, "index.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("tweet_list")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("tweet_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})
