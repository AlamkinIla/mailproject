from datetime import timedelta
from django.utils import timezone
from django.core.mail import send_mail
from .models import Category, Post


def send_weekly_digest():
    last_week = timezone.now() - timedelta(days=7)
    for category in Category.objects.all():
        posts = Post.objects.filter(category=category, created_at__gte=last_week)
        if posts:
            for user in category.subscribers.all():
                message = "\n".join(
                    [f"- {p.title}: http://127.0.0.1:8000{p.get_absolute_url()}" for p in posts]
                )
                send_mail(
                    f'Новости недели в категории {category.name}',
                    f'Здравствуйте, {user.username}!\n\nВот новые статьи этой недели:\n\n{message}',
                    'admin@newsproject.com',
                    [user.email],
                )