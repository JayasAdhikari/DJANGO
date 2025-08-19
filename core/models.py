from django.db import models

class Bio(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField()
    address = models.CharField(max_length=100)
    education = models.CharField(blank=True, null=True, max_length=100)
    phone_number = models.CharField(max_length=100, blank=True, null=True)
    bio_summary = models.TextField(blank=True, null=True)
    gender = models.CharField(
        choices=(
            ('male', 'Male'),
            ('female', 'Female'),
            ('others', 'Others')
        ),
        default="female"
    )
    
    def __str__(self):
        return f"Bio of {self.first_name} {self.last_name}"

    class Meta:
        verbose_name_plural = "Bios"


class Experience(models.Model):
    job_title = models.CharField(max_length=50)
    company = models.CharField(max_length=50)
    company_location = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    job_description = models.TextField()

    def __str__(self):
        return self.job_title

    class Meta:
        verbose_name_plural = "Experiences"


class Projects(models.Model): 
    project_title = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    project_description = models.TextField()
    project_type = models.CharField(max_length=50)

    def __str__(self):
        return self.project_title

    class Meta:
        verbose_name_plural = "Projects"


class Education(models.Model):
    education_level = models.CharField(max_length=50)
    start_date = models.DateField()
    scholarship = models.CharField(max_length=100)
    achievements = models.CharField(max_length=100)

    def __str__(self):
        return self.education_level

    class Meta:
        verbose_name_plural = "Educations"


class Posts(models.Model):
    post_title = models.CharField(max_length=100)
    uploaded_on = models.DateField()
    updated_on = models.DateField(blank=True, null=True)
    post_creator = models.CharField(max_length=100)
    image = models.ImageField()

    def __str__(self):
        return self.post_title

    class Meta:
        verbose_name_plural = "Posts"


class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"
