from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.http import HttpResponse

from .forms import RegisterForm
from .models import EmailConfirmation
from .services import send_confirmation_email
from django.contrib.auth.decorators import login_required


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False  # ⛔ до подтверждения email
            user.save()

            confirmation = EmailConfirmation.objects.create(user=user)
            send_confirmation_email(user.email, confirmation.code)

            return HttpResponse(
                'Регистрация успешна. Проверьте email для подтверждения.'
            )
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})


def confirm_email_view(request, code):
    confirmation = get_object_or_404(
        EmailConfirmation,
        code=code,
        is_confirmed=False
    )

    confirmation.is_confirmed = True
    confirmation.save()

    user = confirmation.user
    user.is_active = True
    user.save()

    login(request, user)

    return render(request, 'users/email_confirmed.html')


@login_required
def profile(request):
    return render(request, 'users/profile.html')