from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from .forms import LessonPlanForm, SignupForm, ContactForm
from .models import LessonPlan, Staff
from .utils import generate_lesson_plan
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.http import HttpResponse
from docx import Document
from django.template.loader import get_template

from django.core.paginator import Paginator
from django.db.models import Q

from django.utils import timezone
from django.contrib.auth import get_user_model
from .models import PageVisit

from datetime import timedelta

from django.contrib.auth.models import User

User = get_user_model()

# New

# New

from .forms import LessonHeaderSettingsForm
from .models import LessonHeaderSettings

import hashlib

# --- FIX for 'usedforsecurity' argument bug in PythonAnywhere / OpenSSL ---
_original_md5 = hashlib.md5

def _patched_md5(data=b"", *args, **kwargs):
    # Remove the unsupported keyword if present
    kwargs.pop("usedforsecurity", None)
    return _original_md5(data, *args, **kwargs)

hashlib.md5 = _patched_md5
# --------------------------------------------------------------------------


from xhtml2pdf import pisa

from datetime import date

import hashlib
from io import BytesIO

# Necessary pages
@login_required
def about(request):
    context = {}
    return render(request, 'pages/about.html', context)

@login_required
def contact(request):
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()
            send_mail(
                f"New Message from {message.name}",
                message.message,
                message.email,
                ['mcqsmonitorinfo@gmail.com'],
            )
            messages.success(request, "Message sent successfully!")
            return redirect('lessonplanner:contact')
    return render(request, 'pages/contact.html', {'form': form})

# terms of use
@login_required
def termsofuse(request):
    return render(request, 'pages/termsofuse.html')
# privacy policy
@login_required
def privacypolicy(request):
    return render(request, 'pages/privacypolicy.html')

# user guide
@login_required
def user_guide(request):
    return render(request,'pages/user_guide.html')

# ---------------------------
# Lesson Plan Views
@login_required
def home(request):
    lessons = LessonPlan.objects.filter(user=request.user)
    total_lessons = lessons.count()
    incomplete_lessons = lessons.filter(
        key_unit_competence__exact=''  # or check other required fields
    ).count()
    # Assuming you have a model or field tracking downloads
    total_downloads = 0

    context = {
        'total_lessons': total_lessons,
        'incomplete_lessons': incomplete_lessons,
        'total_downloads': total_downloads,
    }
    return render(request, 'pages/homepage.html', context)

# ---------------------------
# Authentication Views
# ---------------------------
def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('/')  # Change to your desired landing page
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})


def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('/')  # Change to your desired landing page
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/signin.html', {'form': form})


def signout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('lessonplanner:login')  # Make sure URL name exists

@login_required
def lesson_detail(request, pk):
    lesson = get_object_or_404(LessonPlan, pk=pk)

    # Decide subject language FROM lesson
    subject_clean = lesson.subject.strip().lower()

    is_kinyarwanda = subject_clean == "ikinyarwanda"
    is_french = subject_clean in ["francais", "français", "Francais", "French", "french"]
    is_swahili = subject_clean in ["kiswahili", "swahili"]

    template_en = 'lessonplanner/lesson_detail.html'
    template_rw = 'lessonplanner/lesson_detail_rw.html'
    template_fr = 'lessonplanner/lesson_detail_fr.html'
    template_sw = 'lessonplanner/lesson_detail_sw.html'

    if is_kinyarwanda:
        template = template_rw
    elif is_french:
        template = template_fr
    elif is_swahili:
        template = template_sw
    else:
        template = template_en

    return render(request, template, {'lesson': lesson})


@login_required
def edit_lesson_plan(request, pk):
    lesson = get_object_or_404(LessonPlan, pk=pk, user=request.user)
    if request.method == 'POST':
        form = LessonPlanForm(request.POST, instance=lesson)
        if form.is_valid():
            form.save()
            messages.success(request, "Lesson plan updated successfully!")
            return redirect('lessonplanner:lesson_detail', pk=lesson.pk)
    else:
        form = LessonPlanForm(instance=lesson)
    return render(request, 'lessonplanner/edit_lesson_plan.html', {'form': form, 'lesson': lesson})


@login_required
def create_lesson_plan(request):
    # ✅ ALWAYS define forms first
    header_form = LessonHeaderSettingsForm()
    form = LessonPlanForm()
    # Retrieve or create header settings for the user
    header_settings, created = LessonHeaderSettings.objects.get_or_create(
        user=request.user,
        defaults={'duration': 40}
    )

    if request.method == 'POST':

        # -------------------------
        # 1. Save Header Settings
        # -------------------------
        if 'save_header' in request.POST:
            header_form = LessonHeaderSettingsForm(request.POST, instance=header_settings)
            if header_form.is_valid():
                header_form.save()
                messages.success(request, "Header settings saved successfully!")
            else:
                messages.error(request, "Please fix the header settings errors.")

            # Reload lesson form with updated header settings
            form = LessonPlanForm(initial={
                'school_name': header_settings.school_name or '',
                'teacher_name': header_settings.teacher_name or '',
                'subject': header_settings.subject or '',
                'class_level': header_settings.class_level or '',
                'term': header_settings.term or '',
                'duration': header_settings.duration or '',
                'class_size': header_settings.class_size or '',
                'location': header_settings.location or '',
                'special_needs': header_settings.special_needs or '',
                'language': header_settings.language or '',
            })

        # -------------------------
        # 2. Create Lesson
        # -------------------------
        elif 'create' in request.POST:

            form = LessonPlanForm(request.POST)

            if form.is_valid():

                subject = request.POST.get('subject', '')
                class_level = request.POST.get('class_level', '')
                lesson_title = request.POST.get('lesson_title', '')

                # Generate dynamic content based on the selected subject
                generated_data = generate_lesson_plan(
                    subject=subject,
                    lesson_title=lesson_title,
                    class_level=class_level
                )

                # Merge POST data + generated data
                data = request.POST.copy()
                for key, value in generated_data.items():
                    data[key] = value

                form = LessonPlanForm(data)

                if form.is_valid():
                    lesson = form.save(commit=False)
                    lesson.user = request.user
                    lesson.save()
                    messages.success(request, "Lesson created successfully!")
                    return redirect('lessonplanner:lesson_detail', pk=lesson.pk)
                else:
                    messages.error(request, "Please fix the lesson form errors.")
            else:
                messages.error(request, "Please fix the lesson form errors.")

    # -------------------------
    # GET request: autofill using header settings
    # -------------------------
    else:
        form = LessonPlanForm(initial={
            'school_name': header_settings.school_name or '',
            'teacher_name': header_settings.teacher_name or '',
            'subject': header_settings.subject or '',
            'class_level': header_settings.class_level or '',
            'term': header_settings.term or '',
            'duration': header_settings.duration or '',
            'class_size': header_settings.class_size or '',
            'location': header_settings.location or '',
            'special_needs': header_settings.special_needs or '',
            'language': header_settings.language or '',
        })

        header_form = LessonHeaderSettingsForm(instance=header_settings)

    return render(request, 'lessonplanner/create_lesson_plan.html', {
        'form': form,
        'header_form': header_form,
        'header_settings': header_settings
    })




@login_required
def lesson_list(request):
    # Show only lessons created by the current user
    lessons = LessonPlan.objects.filter(user=request.user).order_by('-date', '-id')

    return render(request, 'lessonplanner/lesson_list.html', {'lessons': lessons})

def lesson_download_pdf(request, pk):
    lesson = LessonPlan.objects.get(pk=pk)

    # Decide subject language from lesson
    subject_clean = (lesson.subject or "").strip().lower()

    is_kinyarwanda = subject_clean == "ikinyarwanda"
    is_french = subject_clean in ["francais", "français", "Francais", "French", "french"]
    is_swahili = subject_clean in ["kiswahili", "swahili"]

    template_en = 'lessonplanner/lesson_pdf.html'
    template_rw = 'lessonplanner/lesson_pdf_rw.html'
    template_fr = 'lessonplanner/lesson_pdf_fr.html'
    template_sw = 'lessonplanner/lesson_pdf_sw.html'

    if is_kinyarwanda:
        template_path = template_rw
    elif is_french:
        template_path = template_fr
    elif is_swahili:
        template_path = template_sw
    else:
        template_path = template_en

    context = {'lesson': lesson}

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = (
        f'attachment; filename="{lesson.lesson_title}.pdf"'
    )

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response, encoding='UTF-8')

    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')

    return response

@login_required
def delete_lesson(request, pk):
    lesson = get_object_or_404(LessonPlan, pk=pk, user=request.user)

    if request.method == "POST":
        lesson.delete()
        messages.success(request, "Lesson deleted successfully!")
        return redirect('lessonplanner:lesson_list')

    # Optional: show a confirmation page
    return render(request, 'lessonplanner/confirm_delete.html', {'lesson': lesson})

@login_required
def dashboard(request):
    lessons = LessonPlan.objects.filter(user=request.user).order_by('-date', '-id')
    return render(request, 'lessonplanner/dashboard.html', {'lessons': lessons})


@login_required
def header_settings(request):
    header_settings, created = LessonHeaderSettings.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = LessonHeaderSettingsForm(request.POST, instance=header_settings)
        if form.is_valid():
            form.save()
            return redirect('lessonplanner:create_lesson_plan')  # redirect to your lesson plan creation page
    else:
        form = LessonHeaderSettingsForm(instance=header_settings)

    return render(request, 'lessonplanner/header_settings.html', {'form': form})

# for staff cvs
def staff_list(request):
        qs = Staff.objects.all()

        # Search
        q = request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(
            Q(name__icontains=q) |
            Q(title__icontains=q) |
            Q(department__icontains=q) |
            Q(skills__icontains=q)
        )

    # Sort
        sort = request.GET.get('sort', 'name_asc')
        if sort == 'name_desc':
            qs = qs.order_by('-name')
        elif sort == 'newest':
            qs = qs.order_by('-created_at')
        else:
            # default: name ascending
            qs = qs.order_by('name')

        # Pagination
        paginator = Paginator(qs, 12)
        page = request.GET.get('page')
        staff_page = paginator.get_page(page)

        return render(request, 'staff/staff_list.html', {
        'staff_page': staff_page,
        'q': q,
        'sort': sort,
    })


def staff_detail(request, slug):
        staff = get_object_or_404(Staff, slug=slug)
        return render(request, 'staff/staff_detail.html', {'staff': staff})

#-----------------App analytics--------------
# views.py


from datetime import timedelta
from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from .models import PageVisit
from lessonplanner.models import LessonPlan


@staff_member_required
def analytics_dashboard(request):
    now = timezone.now()
    today = now.date()
    yesterday = today - timedelta(days=1)

    # ============================
    # VISITOR ANALYTICS (ALL VISITS)
    # ============================
    visitors_today = PageVisit.objects.filter(
        created_at__date=today
    ).count()

    visitors_yesterday = PageVisit.objects.filter(
        created_at__date=yesterday
    ).count()

    visitors_this_month = PageVisit.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    ).count()

    last_month = (now.month - 1) or 12
    last_month_year = now.year if now.month != 1 else now.year - 1

    visitors_last_month = PageVisit.objects.filter(
        created_at__year=last_month_year,
        created_at__month=last_month
    ).count()

    # ============================
    # UNIQUE VISITOR ANALYTICS
    # ============================
    unique_visitors_today = PageVisit.objects.filter(
        created_at__date=today
    ).values("ip_address").distinct().count()

    unique_visitors_yesterday = PageVisit.objects.filter(
        created_at__date=yesterday
    ).values("ip_address").distinct().count()

    unique_visitors_this_month = PageVisit.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    ).values("ip_address").distinct().count()

    unique_visitors_last_month = PageVisit.objects.filter(
        created_at__year=last_month_year,
        created_at__month=last_month
    ).values("ip_address").distinct().count()

    total_unique_visitors = PageVisit.objects.values(
        "ip_address"
    ).distinct().count()

    # ============================
    # LESSON ANALYTICS
    # ============================
    lessons_today = LessonPlan.objects.filter(
        created_at__date=today
    ).count()

    lessons_yesterday = LessonPlan.objects.filter(
        created_at__date=yesterday
    ).count()

    lessons_this_month = LessonPlan.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    ).count()

    lessons_last_month = LessonPlan.objects.filter(
        created_at__year=last_month_year,
        created_at__month=last_month
    ).count()

    total_lessons = LessonPlan.objects.count()

    # ============================
    # USER ANALYTICS
    # ============================
    total_users = User.objects.count()

    active_since = now - timedelta(days=30)
    active_users = User.objects.filter(
        last_login__gte=active_since
    ).count()

    # ============================
    # CONTEXT
    # ============================
    context = {
        # All visits
        "visitors_today": visitors_today,
        "visitors_yesterday": visitors_yesterday,
        "visitors_this_month": visitors_this_month,
        "visitors_last_month": visitors_last_month,

        # Unique visitors
        "unique_visitors_today": unique_visitors_today,
        "unique_visitors_yesterday": unique_visitors_yesterday,
        "unique_visitors_this_month": unique_visitors_this_month,
        "unique_visitors_last_month": unique_visitors_last_month,
        "total_unique_visitors": total_unique_visitors,

        # Lessons
        "lessons_today": lessons_today,
        "lessons_yesterday": lessons_yesterday,
        "lessons_this_month": lessons_this_month,
        "lessons_last_month": lessons_last_month,
        "total_lessons": total_lessons,

        # Users
        "total_users": total_users,
        "active_users": active_users,
    }

    return render(request, "pages/analytics_dashboard.html", context)





