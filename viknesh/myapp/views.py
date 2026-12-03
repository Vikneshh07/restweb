from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactMessageForm


def restaurant(request):
    return render(request, 'myapp/index.html')


def menu(request):
    return render(request, 'myapp/menu.html')


def contact(request):
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks for your message. We will be in touch soon.')
            return redirect('contact')
    else:
        form = ContactMessageForm()

    return render(request, 'myapp/contact.html', {'form': form})


def team(request):
    return render(request, 'myapp/admin.html')
