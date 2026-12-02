

# Create your views here.


from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from django.urls import reverse

from .forms import LoginForm
from .models import User


class SchoolLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse('accounts:dashboard')


class SchoolLogoutView(LogoutView):
    next_page = 'accounts:login'


@login_required
def dashboard(request):
    user = request.user

    if user.role == User.Role.ADMIN:
        if user.is_staff or user.is_superuser:
            from django.shortcuts import redirect
            return redirect('admin:index')
        raise PermissionDenied

    return render(request, 'accounts/dashboard.html')
