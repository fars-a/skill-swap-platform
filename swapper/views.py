from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile, Skill, SwapRequest
from .forms import UserRegistrationForm, UserProfileForm, SkillForm, SwapRequestForm

def register(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        if user_form.is_valid():
            new_user = user_form.save(commit=False)
            new_user.set_password(user_form.cleaned_data['password'])
            new_user.save()
            Profile.objects.create(user=new_user)
            login(request, new_user)
            return redirect('home')
    else:
        user_form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'user_form': user_form})

@login_required
def home(request):
    skills = Skill.objects.exclude(user=request.user).order_by('-created_at')
    return render(request, 'swapper/home.html', {'skills': skills})

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    
    my_skills = Skill.objects.filter(user=request.user)
    return render(request, 'swapper/profile.html', {'form': form, 'my_skills': my_skills, 'profile': profile})

@login_required
def skill_create(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.user = request.user
            skill.save()
            return redirect('profile')
    else:
        form = SkillForm()
    return render(request, 'swapper/skill_form.html', {'form': form})

@login_required
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        skill.delete()
        return redirect('profile')
    return render(request, 'swapper/skill_confirm_delete.html', {'skill': skill})

@login_required
def request_swap(request, pk):
    requested_skill = get_object_or_404(Skill, pk=pk)
    if requested_skill.user == request.user:
        return redirect('home') # Cannot request own skill
        
    if request.method == 'POST':
        form = SwapRequestForm(request.user, request.POST)
        if form.is_valid():
            swap_request = form.save(commit=False)
            swap_request.sender = request.user
            swap_request.receiver = requested_skill.user
            swap_request.requested_skill = requested_skill
            swap_request.save()
            return redirect('manage_requests')
    else:
        form = SwapRequestForm(sender=request.user)
        
    # User might not have any skills to offer...
    user_has_skills = Skill.objects.filter(user=request.user).exists()
    
    return render(request, 'swapper/request_swap.html', {'form': form, 'requested_skill': requested_skill, 'user_has_skills': user_has_skills})

@login_required
def manage_requests(request):
    incoming_requests = SwapRequest.objects.filter(receiver=request.user).order_by('-created_at')
    outgoing_requests = SwapRequest.objects.filter(sender=request.user).order_by('-created_at')
    return render(request, 'swapper/manage_requests.html', {
        'incoming_requests': incoming_requests,
        'outgoing_requests': outgoing_requests
    })

@login_required
def request_action(request, pk, action):
    swap_request = get_object_or_404(SwapRequest, pk=pk, receiver=request.user)
    if action == 'accept':
        swap_request.status = 'Accepted'
        swap_request.save()
    elif action == 'decline':
        swap_request.status = 'Declined'
        swap_request.save()
    return redirect('manage_requests')

