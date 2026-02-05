from django.urls import path
from . import views
from django.contrib.auth import views as auth_view
from django.contrib.auth.views import LogoutView
from .forms import MyPasswordResetForm, MyPasswordChangeForm, MySetPasswordForm
from django.urls import reverse_lazy

app_name = 'lessonplanner'

urlpatterns = [
    # Lesson plan
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('termsofuse/', views.termsofuse, name='termsofuse'),
    path('privacypolicy/', views.privacypolicy, name='privacypolicy'),
    path('user_guide/',views.user_guide, name='user_guide'),
    path('lessons/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('create-lesson/', views.create_lesson_plan, name='create_lesson_plan'),
    path('header-settings/', views.header_settings, name='header_settings'),
    path('lesson/<int:pk>/edit/', views.edit_lesson_plan, name='edit_lesson_plan'),
    path('lessons/', views.lesson_list, name='lesson_list'),
    path('lessons/<int:pk>/download_pdf/', views.lesson_download_pdf, name='lesson_download_pdf'),
    path('lessons/<int:pk>/delete/', views.delete_lesson, name='delete_lesson'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("analytics/", views.analytics_dashboard, name="analytics_dashboard"),

    # Staff cv

    path("staff/", views.staff_list, name="staff_list"),
    path("staff/<slug:slug>/", views.staff_detail, name="staff_detail"),

    # Authentication
    path('signup/', views.signup, name="signup"),
    path('accounts/login/', views.signin, name='login'),
    path('accounts/logout/', views.signout, name='logout'),

    # Password change
    path(
        'password_change/',
        auth_view.PasswordChangeView.as_view(
            template_name='accounts/New/changepassword.html',
            form_class=MyPasswordChangeForm,
            success_url=reverse_lazy('lessonplanner:passwordchangedone')
        ),
        name='passwordchange'
    ),
    path(
        'passwordchangedone/',
        auth_view.PasswordChangeDoneView.as_view(
            template_name='accounts/New/passwordchangedone.html'
        ),
        name='passwordchangedone'
    ),

    # Password reset
    path(
        'password-reset/',
        auth_view.PasswordResetView.as_view(
            template_name='accounts/New/password_reset.html',
            form_class=MyPasswordResetForm
        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        auth_view.PasswordResetDoneView.as_view(
            template_name='accounts/New/password_reset_done.html'
        ),
        name='password_reset_done'
    ),
    path(
        'password-reset-confirm/<uidb64>/<token>/',
        auth_view.PasswordResetConfirmView.as_view(
            template_name='accounts/New/password_reset_confirm.html',
            form_class=MySetPasswordForm
        ),
        name='password_reset_confirm'
    ),
    path(
        'password-reset-complete/',
        auth_view.PasswordResetCompleteView.as_view(
            template_name='accounts/New/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),

    # path('<int:pk>/download/', views.download_lesson_pdf, name='download_lesson_pdf'),
]
