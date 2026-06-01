from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name='Kurs nomi')
    description = models.TextField(null=True, blank=True, verbose_name='Tavsif')
    poster = models.ImageField(upload_to='course/images/', null=True, blank=True, verbose_name='Rasm')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan')

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'
        ordering = ['-created']

    def __str__(self):
        return self.name


class Student(models.Model):
    full_name = models.CharField(max_length=255, verbose_name='To\'liq ismi')
    age = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name='Yoshi')
    email = models.EmailField(null=True, blank=True, verbose_name='Email')
    photo = models.ImageField(upload_to='students/', null=True, blank=True, verbose_name='Rasmi')
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students',
        verbose_name='Kursi'
    )

    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Studentlar'
        ordering = ['full_name']

    def __str__(self):
        return self.full_name
