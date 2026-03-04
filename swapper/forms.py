from django import forms
from django.contrib.auth.models import User
from .models import Profile, Skill, SwapRequest

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'profile_picture']

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['title', 'description', 'category', 'level']

class SwapRequestForm(forms.ModelForm):
    def __init__(self, sender, *args, **kwargs):
        super(SwapRequestForm, self).__init__(*args, **kwargs)
        self.fields['offered_skill'].queryset = Skill.objects.filter(user=sender)

    class Meta:
        model = SwapRequest
        fields = ['offered_skill', 'message']
