# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from .models import Author, Book

# @receiver(post_save, sender = Author)
# def author_created(sender, instance, created, **kwargs):
#     if created:
#         print(f"New author has been added: {instance.name}")

# @receiver(post_save, sender=Book)
# def book_created(sender, instance, created, **kwargs):
#     if created:
#         print(f"New book has been added: {instance.title}")


from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.core.mail import send_mail
from django.contrib import messages


@receiver(user_logged_in)
def student_logged_in(sender, request, user, **kwargs):
    
    send_mail(
        subject="Student logged in",
        message=f"{user.username} has logged in site.",
        from_email=None,  
        recipient_list=['rahimovshohjahon69@gmail.com'],  
        fail_silently=False,
    )
    
    messages.success(request, "Successfully logged in!")


@receiver(user_logged_out)
def student_logged_out(sender, request, user, **kwargs):
    
    send_mail(
        subject="Student has left the site",
        message=f"{user.username} saytni logout qildi.",
        from_email=None,
        recipient_list=['rahimovshohjahon69@gmail.com'],
        fail_silently=False,
    )
