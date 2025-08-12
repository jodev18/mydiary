from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class DiaryEntry(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Diary Entries"
    
    def __str__(self):
        return f"{self.title} - {self.author.username}"
    
    def get_absolute_url(self):
        return reverse('diary:entry_detail', kwargs={'pk': self.pk})