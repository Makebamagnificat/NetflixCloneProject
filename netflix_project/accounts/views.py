from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import CustomUserCreationForm
import stripe
from django.conf import settings
from .models import Profile
from .forms import ProfileForm
from django.contrib.auth.decorators import login_required

stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
def subscribe(request):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price': 'PRICE_ID',  # from Stripe
            'quantity': 1,
        }],
        mode='subscription',
        success_url=request.build_absolute_uri('/success/'),
        cancel_url=request.build_absolute_uri('/cancel/'),
        customer_email=request.user.email,
    )
    return redirect(session.url)


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def profile_list(request):
    profiles = Profile.objects.filter(user=request.user)
    return render(request, 'profiles.html', {'profiles': profiles})

def add_profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('profile_list')
    else:
        form = ProfileForm()
    return render(request, 'add_profile.html', {'form': form})


def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    # Use Django default login template
    pass

def checkout(request):
    if request.method == 'POST':
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price': 'price_id_here',
                'quantity': 1,
            }],
            mode='subscription',
            success_url='http://localhost:8000/success/',
            cancel_url='http://localhost:8000/cancel/',
        )
        return redirect(session.url)
    return render(request, 'accounts/checkout.html')

def home(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    movies = Movie.objects.all()
    
    if category_id:
        movies = movies.filter(category_id=category_id)
    if query:
        movies = movies.filter(title__icontains=query)
    
    categories = Category.objects.all()
    return render(request, 'home.html', {'movies': movies, 'categories': categories})