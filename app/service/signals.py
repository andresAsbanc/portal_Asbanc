from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Type
from django.db.models import Count


# @receiver(post_save, sender=Type, dispatch_uid="type_post_save")
# def save_email(sender, instance, created, **kwargs):
#     Type.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
    # if created:
    # sendmail = SendMail(
    #     attachments=instance.attachments,
    #     subject=instance.subject,
    #     body=instance.data,
    #     from_email=f'{settings.SENDGRID_EMAIL}',
    #     to=instance.email_to)
    # sendmail.send_mail()
