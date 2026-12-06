from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST


def login_view(request):
    # Already signed in? Skip the form and go to the lounge.
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        uname = request.POST.get('username', '')
        pwd = request.POST.get('password', '')

        # authenticate() only CHECKS the credentials; it returns a User or None.
        user = authenticate(request, username=uname, password=pwd)

        if user is not None:
            # login() is what actually starts the session / sets the cookie.
            login(request, user)
            # Honour ?next= from @login_required, otherwise use LOGIN_REDIRECT_URL.
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and next_url.startswith('/') and not next_url.startswith('//'):
                return redirect(next_url)
            return redirect('dashboard')

        # Generic message: never reveal whether the username or password was wrong.
        messages.error(request, 'Invalid username or password.')

    return render(request, 'lounge/login.html')


@login_required
def dashboard(request):
    # Never runs for a signed-out visitor: Django redirects to LOGIN_URL first.
    return render(request, 'lounge/dashboard.html')


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been signed out.')
    return redirect('login')
