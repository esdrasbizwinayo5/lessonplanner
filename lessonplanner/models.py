from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

from django.utils.text import slugify
from django.urls import reverse

import re
from django.utils.safestring import mark_safe


User = get_user_model()  # Better for custom user models

class LessonPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    LANGUAGE_CHOICES = [
    ('English', 'English'),
    ('Ikinyarwanda', 'Ikinyarwanda'),
    ('Francais', 'Francais'),
    ('Kiswahili', 'Kiswahili'),
    ]


    # Basic information
    school_name = models.CharField(max_length=200)
    teacher_name = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    class_level = models.CharField(max_length=100)
    term = models.CharField(max_length=50)
    date = models.DateField(default=timezone.now)
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    class_size = models.IntegerField(null=True, blank=True)
    location = models.CharField(max_length=200)
    special_needs = models.CharField(max_length=200, blank=True, null=True)
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES, default='English')

    # Lesson overview
    unit_number = models.CharField(max_length=20)
    unit_title = models.CharField(max_length=200)
    key_unit_competence = models.TextField()
    lesson_number = models.CharField(max_length=20)
    lesson_title = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    objectives = models.TextField(blank=True, null=True)
    materials = models.TextField(blank=True, null=True)
    
    # Introduction
    introduction_teacher = models.TextField(blank=True, null=True)
    introduction_learner = models.TextField(blank=True, null=True)
    introduction_generic = models.TextField(blank=True, null=True)
    
    # Development
    development_teacher = models.TextField(blank=True, null=True)
    development_learner = models.TextField(blank=True, null=True)
    development_generic = models.TextField(blank=True, null=True)
    
    # Conclusion
    conclusion_teacher = models.TextField(blank=True, null=True)
    conclusion_learner = models.TextField(blank=True, null=True)
    conclusion_generic = models.TextField(blank=True, null=True)
    
    # Extra
    references = models.TextField(blank=True, null=True)
    teacher_evaluation = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-date', 'unit_number', 'lesson_number']  # Optional: makes querying sorted results easier
        verbose_name = 'Lesson Plan'
        verbose_name_plural = 'Lesson Plans'

    def __str__(self):
        return f"{self.lesson_title} - {self.subject} ({self.class_level})"


class LessonHeaderSettings(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="lesson_header_settings")
    LANGUAGE_CHOICES = [
    ('English', 'English'),
    ('Ikinyarwanda', 'Ikinyarwanda'),
    ('Francais', 'Francais'),
    ('Kiswahili', 'Kiswahili'),
    ]

    # Basic information
    school_name = models.CharField(max_length=200)
    teacher_name = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    class_level = models.CharField(max_length=100)
    term = models.CharField(max_length=50)
    duration = models.IntegerField(default=45)  # Set a default duration
    class_size = models.PositiveIntegerField(default=35)
    location = models.CharField(max_length=200)
    special_needs = models.CharField(max_length=200, blank=True, null=True)
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES, default='English')

    def __str__(self):
        return f"Header Settings for {self.user.username}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"

# For staff cv

def staff_photo_upload_to(instance, filename):
    return f"staff_photos/{instance.slug or instance.name}/{filename}"

class Staff(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)  # ← NEW

    title = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to="staff/", blank=True, null=True)

    # Personal Info
    place_of_birth = models.CharField(max_length=200, blank=True)
    nationality = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)

    # Text fields storing lists separated by linebreaks
    education = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    experience = models.TextField(blank=True)
    certificates = models.TextField(blank=True)
    research_interests = models.TextField(blank=True)
    publications = models.TextField(blank=True)
    languages = models.TextField(blank=True)
    strengths = models.TextField(blank=True)
    hobbies = models.TextField(blank=True)
    references_field = models.TextField(blank=True)

    # ---------- NEW: Auto-generate slug ----------
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            # Ensure unique slug
            while Staff.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    # ---------- Use slug for profile page ----------
    def get_absolute_url(self):
        return reverse('staff_detail', args=[self.slug])

    # For links in publications


    def make_links_clickable(self, text):
        """
        Converts URLs inside any text into clickable HTML links.
        """

        if not text:
            return ""

        # URL detection (http, https, www)
        url_pattern = r'(https?://[^\s]+|www\.[^\s]+)'

        def replacer(match):
            url = match.group(0)
            if not url.startswith("http"):
                url = "https://" + url
            return f'<a href="{url}" target="_blank" rel="noopener">{match.group(0)}</a>'

        linked_text = re.sub(url_pattern, replacer, text)
        return mark_safe(linked_text)  # allow HTML rendering safely

    @property
    def publications_rendered(self):
        return [self.make_links_clickable(item) for item in self.publications_list]


    # ---------- Lists ----------
    @property
    def education_list(self):
        return [e.strip() for e in self.education.split("\n") if e.strip()]

    @property
    def skills_list(self):
        return [e.strip() for e in self.skills.split("\n") if e.strip()]

    @property
    def experience_list(self):
        return [e.strip() for e in self.experience.split("\n") if e.strip()]

    @property
    def certificates_list(self):
        return [e.strip() for e in self.certificates.split("\n") if e.strip()]

    @property
    def research_interests_list(self):
        return [e.strip() for e in self.research_interests.split("\n") if e.strip()]

    @property
    def publications_list(self):
        return [e.strip() for e in self.publications.split("\n") if e.strip()]

    @property
    def languages_list(self):
        return [e.strip() for e in self.languages.split("\n") if e.strip()]

    @property
    def strengths_list(self):
        return [e.strip() for e in self.strengths.split("\n") if e.strip()]

    @property
    def hobbies_list(self):
        return [e.strip() for e in self.hobbies.split("\n") if e.strip()]

    @property
    def references_list(self):
        return [e.strip() for e in self.references_field.split("\n") if e.strip()]

    def __str__(self):
        return self.name

# ---------------------------

class PageVisitOLD(models.Model):
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    path = models.CharField(max_length=255)
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ip_address} - {self.path}"

# pages/models.py
class PageVisit(models.Model):
    ip_address = models.CharField(max_length=45, null=True, blank=True)
    path = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ip_address} - {self.path}"





