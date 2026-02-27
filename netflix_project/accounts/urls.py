from django.urls import path
from django.contrib.auth.views import LogoutView
   
from . import views

app_name = 'accounts'

urlpatterns = [
    # Signup / Registration
    path('signup/', views.signup, name='signup'),

    # Login (custom)
    path('login/', views.login_view, name='login'),

    # Logout (built-in)
    path('logout/', LogoutView.as_view(next_page='streaming:home'), name='logout'),

    # Checkout / subscription
    path('checkout/', views.checkout, name='checkout'),

]

