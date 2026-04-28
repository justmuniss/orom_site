from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=500)
    experience_years = models.IntegerField()
    image = models.ImageField(upload_to='teachers/', null=True, blank=True)  # 👈 MUHIM
    is_director = models.BooleanField(default=False)
    info = models.TextField(blank=True, null=True)
    is_teacher = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='students/', null=True, blank=True) # Rasm uchun maydon
    is_excellent = models.BooleanField(default=False)
    has_certificate = models.BooleanField(default=False)
    grade = models.CharField(max_length=10, verbose_name="Sinf", null=True, blank=True) # Sinfini ko'rsatish uchun

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='events/',null=True, blank=True) # Bu yerda 'image' bo'lishi kerak

class EventImage(models.Model):
    event = models.ForeignKey(Event, related_name='images', on_delete=models.CASCADE) # models.CASCADE katta harfda
    image = models.ImageField(upload_to='events/gallery/')

class SchoolStatistic(models.Model):
    icon = models.CharField(max_length=50, help_text="Masalan: 🎓, 🏫, 👨‍🎓")
    label = models.CharField(max_length=100) # Masalan: O'quvchilar soni
    count = models.IntegerField()

    def __str__(self):
        return self.label


class Gallery(models.Model):
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Rasm {self.id}"


class History(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    image = models.ImageField(upload_to='history/')

    def __str__(self):
        return self.title