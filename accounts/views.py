
import logging

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm


logger = logging.getLogger(__name__)


def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            logger.info(
                "New user registered: user ID=%s, role=%s",
                user.id,
                user.role
            )

            messages.success(request, 'ثبت نام با موفقیت انجام شد.')
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def home_view(request):
    return render(request, 'accounts/home.html')
