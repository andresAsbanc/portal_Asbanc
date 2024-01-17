from django.contrib.auth.models import AbstractUser, Group, UnicodeUsernameValidator
from django.db.models import CharField, DateTimeField, EmailField, BooleanField
from django.urls import reverse
from django.utils.translation import ugettext_lazy as _


class User(AbstractUser):
    # First Name and Last Name do not cover name patterns
    # around the globe.
    name = CharField(_("Name of User"), blank=True, max_length=255)
    password_change_date = DateTimeField(auto_now_add=True, null=True)
    email = EmailField(_('email address'), blank=True, unique=False)

    def get_absolute_url(self):
        return reverse("users:detail", kwargs={"username": self.username})

    class Meta:
        verbose_name = u'Usuarios'
        verbose_name_plural = u'Usuarios'


# GROUPS
Group.add_to_class('is_active', BooleanField(verbose_name=u'Activado', default=True))
