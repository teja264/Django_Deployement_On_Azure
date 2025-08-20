from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .models import Profile, Skill
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm, ProfileForm, SkillForm
from .utils import search_profiles, paginate_profiles

# Create your views here.

def login_user(request):
    page = "login"
    if request.user.is_authenticated:
        return redirect('profiles') 
    if request.method == "POST":
        username = request.POST['username'].lower()
        password = request.POST['password']
        try:
            user = User.objects.get(username=username)
        except:
            messages.error(request, "Username doesnot exists!")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(request.GET['next'] if 'next' in request.GET else 'account')
        else:
            messages.error(request, "Username or Password is incorrect!")
    return render(request, 'users/login_register.html')

def logout_user(request):
    logout(request)
    messages.warning(request, "User successfully logged out!")
    return redirect('login')

def register_user(request):

    if request.user.is_authenticated:
        return redirect('profiles')

    page = "register"
    form = CustomUserCreationForm()

    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()

            messages.success(request, "Successfully registered user!")

            login(request, user)
            return redirect('edit-account')
        else:
            messages.error(request, "Error while registering user!")

    context = {"page":page, "form":form}
    return render(request, 'users/login_register.html', context)

def profiles(request):
    profiles,search_query = search_profiles(request)
    custom_range, profiles = paginate_profiles(request, profiles, 1)
    context = {"profiles":profiles, "search_query":search_query, "custom_range": custom_range}
    return render(request, "users/profiles.html", context)

def user_profile(request,pk):
    profile = Profile.objects.get(id=pk)
    top_skills = profile.skill_set.exclude(description__exact="")
    other_skills = profile.skill_set.filter(description="")
    context = {'profile':profile, 'top_skills':top_skills, 'other_skills':other_skills}
    return render(request, 'users/user-profile.html', context)

@login_required(login_url='login')
def user_account(request):
    profile = request.user.profile
    projects = profile.project_set.all()
    skills = profile.skill_set.all()
    context = {"profile":profile, "projects":projects, "skills":skills}
    return render(request, 'users/account.html', context)

@login_required(login_url='login')
def edit_account(request):
    profile = request.user.profile
    form = ProfileForm(instance=profile)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('account')
    context = {"form":form}
    return render(request, 'users/profile_form.html', context)

@login_required(login_url='login')
def create_skill(request):
    profile = request.user.profile
    form = SkillForm()
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.owner = profile
            skill.save()
            messages.success(request, "Successfully added new skill!")
            return redirect('account')
    context = {"form":form}
    return render(request, 'users/skill_form.html', context)

@login_required(login_url='login')
def update_skill(request, pk):
    profile = request.user.profile
    skill = profile.skill_set.get(id=pk)
    form = SkillForm(instance=skill)
    if request.method == "POST":
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, "Successfully updated skill!")
            return redirect('account')
    context = {"form":form}
    return render(request, 'users/skill_form.html', context)

@login_required(login_url='login')
def delete_skill(request,pk):
    profile = request.user.profile
    skill = profile.skill_set.get(id=pk)
    if request.method == "POST":
        skill.delete()
        messages.success(request, "Successfully deleted skill!")
        return redirect('account')
    context = {"object":skill}
    return render(request, 'delete_template.html', context)
