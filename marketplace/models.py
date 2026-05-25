from django.db import models
from django.conf import settings


class Gig(models.Model):

    CATEGORY_CHOICES = (
        ('web', 'Web Development'),
        ('mobile', 'Mobile Development'),
        ('uiux', 'UI/UX Design'),
        ('ai', 'AI & Automation'),
        ('cybersecurity', 'Cybersecurity'),
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

class Proposal(models.Model):

    gig = models.ForeignKey(
        Gig,
        on_delete=models.CASCADE
    )

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Proposal for {self.gig.title}"


class Message(models.Model):

        sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_messages'
        )

        reciever = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.CASCADE,
            related_name='received_messages'
        )

        content = models.TextField()

        timestamp = models.DateTimeField(
            auto_now_add=True
        )
        def __str__(self):
            return f"{self.sender} -> {self.reciever}"