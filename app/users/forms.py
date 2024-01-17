from django.contrib.auth import get_user_model, forms as Uforms
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.core.exceptions import ValidationError
from django.utils.translation import ugettext_lazy as _
from django.core.exceptions import ObjectDoesNotExist
from django.conf import settings
from django.urls import reverse
from django.contrib.auth.models import Group
from app.extra.models import Email
from django import forms
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

User = get_user_model()


class UserChangeForm(Uforms.UserChangeForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            if self.instance.pk:
                self.fields['groups'].widget = forms.Select(
                    choices=[('', '-----------')] + [(addr.id, addr) for addr in Group.objects.filter(is_active=True)])
                if self.instance.groups.exists():
                    self.initial['groups'] = self.instance.groups.last().id

        except ObjectDoesNotExist:
            pass

    def clean_groups(self):
        group_id = self.cleaned_data.get('groups')
        groups = None
        if group_id:
            groups = Group.objects.filter(id=group_id.id)
        return groups

    groups = forms.ModelChoiceField(
        queryset=Group.objects.filter(is_active=True),
        label=u'Perfil',
        widget=forms.Select(),
        required=False
    )

    class Meta(Uforms.UserChangeForm.Meta):
        model = User


class UserCreationForm(Uforms.UserCreationForm):
    error_message = Uforms.UserCreationForm.error_messages.update(
        {"duplicate_username": _("This username has already been taken.")}
    )

    class Meta(Uforms.UserCreationForm.Meta):
        model = User

    def clean_username(self):
        username = self.cleaned_data["username"]

        try:
            User.objects.get(username=username)
        except User.DoesNotExist:
            return username

        raise ValidationError(self.error_messages["duplicate_username"])


class GroupForms(forms.ModelForm):
    class Meta:
        model = Group
        fields = '__all__'


class PasswordResetForm(forms.Form):
    email = forms.EmailField(label=_("Email"), max_length=254)

    def send_mail(self, context, to_email):
        """
        Send a django.core.mail.EmailMultiAlternatives to `to_email`.
        """

        Email.objects.create(
                             type=Email.PASSWORD,
                             email_to=to_email,
                             subject=f'Recuperar Contraseña Asbanc',
                             data='<div class="container">' \
                                  f'<p>Estimado {context.get("user").first_name}</p>'\
                                  f'<p>Para recuperar la contraseña del sistema ASBANC haga clic en , haga clic en <a href="{settings.BASE_URL}{reverse("password_reset_confirm", kwargs={"uidb64": context.get("uid"), "token": context.get("token")})}">Recuperar Contraseña</a> </p>' \
                                  '<p></p>' \
                                  '<p>Atentamente,</p>' \
                                  '<p>Sistema de Recuperación ASBANC</p>' \
                                  '</div>'
                             )

    def get_users(self, email):
        """Given an email, return matching user(s) who should receive a reset.

        This allows subclasses to more easily customize the default policies
        that prevent inactive users and users with unusable passwords from
        resetting their password.
        """
        active_users = User._default_manager.filter(**{
            '%s__iexact' % User.get_email_field_name(): email,
            'is_active': True,
        })
        return (u for u in active_users if u.has_usable_password())

    def save(self, domain_override=None,
             use_https=False, token_generator=default_token_generator,
             request=None,
             extra_email_context=None):
        """
        Generate a one-use only link for resetting password and send it to the
        user.
        """
        email = self.cleaned_data["email"]
        for user in self.get_users(email):
            if not domain_override:
                current_site = get_current_site(request)
                site_name = current_site.name
                domain = current_site.domain
            else:
                site_name = domain = domain_override
            context = {
                'email': email,
                'domain': domain,
                'site_name': site_name,
                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                'user': user,
                'token': token_generator.make_token(user),
                'protocol': 'https' if use_https else 'http',
                **(extra_email_context or {}),
            }
            self.send_mail(context, email,
            )
