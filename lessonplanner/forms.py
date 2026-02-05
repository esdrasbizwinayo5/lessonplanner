from django import forms
from .models import LessonPlan, ContactMessage, LessonHeaderSettings
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import (
    UserCreationForm,
    PasswordResetForm,
    PasswordChangeForm,
    SetPasswordForm
)
from .utils import generate_lesson_plan  # ✅ make sure you have this function

User = get_user_model()  # This is correct; no need to import User again


# Signup form
class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


# Password change form
class MyPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        label='Old Password',
        widget=forms.PasswordInput(attrs={
            'autofocus': True,  # removed extra space
            'autocomplete': 'current-password',  # fixed typo: autocmplete → autocomplete
            'class': 'form-control'
        })
    )
    new_password1 = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput(attrs={
            'autocomplete': 'new-password',  # Use 'new-password' for new password field
            'class': 'form-control'
        })
    )
    new_password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'autocomplete': 'new-password',
            'class': 'form-control'
        })
    )


# Password reset form
class MyPasswordResetForm(PasswordResetForm):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )


# Set new password form
class MySetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput(attrs={
            'autocomplete': 'new-password',
            'class': 'form-control'
        })
    )
    new_password2 = forms.CharField(
        label='Confirm New Password',
        widget=forms.PasswordInput(attrs={
            'autocomplete': 'new-password',
            'class': 'form-control'
        })
    )


# Lesson plan form

class LessonPlanForm(forms.ModelForm):

    class Meta:
        model = LessonPlan
        fields = [
            'school_name', 'teacher_name', 'subject', 'class_level',
            'term', 'date', 'duration', 'class_size', 'location',
            'special_needs', 'language',
            'unit_number', 'unit_title', 'key_unit_competence',
            'lesson_number', 'lesson_title',
            'objectives', 'materials', 'introduction_teacher', 'introduction_learner', 'introduction_generic',
            'development_teacher', 'development_learner', 'development_generic', 'conclusion_teacher',
            'conclusion_learner', 'conclusion_generic', 'references', 'teacher_evaluation',
        ]

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'key_unit_competence': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'class_size': forms.NumberInput(attrs={"placeholder": "-----"}),
        }

    def __init__(self, *args, **kwargs):
        # pop AI-related context variables if passed from view
        subject = kwargs.pop('subject', None)
        topic = kwargs.pop('topic', None)
        class_level = kwargs.pop('class_level', None)
        lesson_title = kwargs.pop('lesson_title', None)
        super().__init__(*args, **kwargs)

        # ✅ Only prefill if all required info is provided
        if subject and topic and class_level:
            ai_content = generate_lesson_plan(subject, topic, class_level, lesson_title)

            # Prefill multiple fields safely
            self.fields['objectives'].initial = ai_content.get('objectives', '')
            self.fields['materials'].initial = ai_content.get('materials', '')
            self.fields['introduction_teacher'].initial = ai_content.get('introduction_teacher', '')
            self.fields['introduction_learner'].initial = ai_content.get('introduction_learner', '')
            self.fields['introduction_generic'].initial = ai_content.get('introduction_generic', '')
            self.fields['development_teacher'].initial = ai_content.get('development_teacher', '')
            self.fields['development_learner'].initial = ai_content.get('development_learner', '')
            self.fields['development_generic'].initial = ai_content.get('development_generic', '')
            self.fields['conclusion_teacher'].initial = ai_content.get('conclusion_teacher', '')
            self.fields['conclusion_learner'].initial = ai_content.get('conclusion_learner', '')
            self.fields['conclusion_generic'].initial = ai_content.get('conclusion_generic', '')
# Contact form

class LessonHeaderSettingsForm(forms.ModelForm):
    class Meta:
        model = LessonHeaderSettings
        fields = ['school_name', 'teacher_name', 'subject', 'class_level', 'term', 'duration', 'class_size', \
                  'location', 'special_needs', 'language']
        widgets = {
            field: forms.TextInput(attrs={'class': 'form-control', 'placeholder': field.replace('_', ' ').capitalize()})
            for field in ['school_name', 'teacher_name', 'subject', 'class_level', 'term', 'duration', 'class_size', \
                          'location', 'special_needs', 'language']
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message', 'rows': 4}),
        }



        
