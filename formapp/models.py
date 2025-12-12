from django.db import models

class FormEntry(models.Model):
    # 0 = Draft, 1 = Submitted
    STATUS_CHOICES = (
        (0, 'Draft'),
        (1, 'Submitted'),
    )

    # Stores dynamic form fields as JSON
    entry_data = models.JSONField(default=dict)
    
    # Standard Integer fields per your style
    status = models.PositiveSmallIntegerField(default=0, choices=STATUS_CHOICES)
    delete_status = models.PositiveSmallIntegerField(default=0)
    
    created_by = models.CharField(max_length=100, blank=True, null=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_date']

    def __str__(self):
        return f"Entry {self.id} (Status: {self.status})"