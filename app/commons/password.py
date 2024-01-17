from django.core.exceptions import ValidationError
from django.utils.translation import ngettext, ugettext as _


class MinimumLengthValidator:
    """
    Validate whether the password is of a minimum length.
    """

    def __init__(self, min_length=10):
        self.min_length = min_length

    def validate(self, password, user=None):
        if len(password) < self.min_length:
            raise ValidationError(
                ngettext(
                    "This password is too short. It must contain at least %(min_length)d character.",
                    "This password is too short. It must contain at least %(min_length)d characters.",
                    self.min_length
                ),
                code='password_too_short',
                params={'min_length': self.min_length},
            )

    def get_help_text(self):
        return ngettext(
            "Your password must contain at least %(min_length)d character.",
            "Your password must contain at least %(min_length)d characters.",
            self.min_length
        ) % {'min_length': self.min_length}


class PasswordValidatorSpecialCharacters:

    """
    Validate whether the password is of a minimum length special characters.
    """

    def __init__(self, min_length=1):
        self.min_length = min_length

    def validate(self, password, user=None):
        special_characters = "[~\!@#\$%\^&\*\(\)_\+{}\":;'\[\]]"
        if not any(char.isdigit() for char in password):
            raise ValidationError(
                _('Esta contraseña debe contener al menos %(min_length)d digitos.') % {'min_length': self.min_length})
        if not any(char.isalpha() for char in password):
            raise ValidationError(
                _('Esta contraseña debe contener al menos %(min_length)d letras.') % {'min_length': self.min_length})
        if not any(char in special_characters for char in password):
            raise ValidationError(_('Esta contraseña debe contener al menos %(min_length)d caracteres especiales.') % {
                'min_length': self.min_length})

    def get_help_text(self):
        return ngettext(
            "Su contraseña debe contener al menos %(min_length)d caracteres especiales.",
            "Su contraseña debe contener al menos %(min_length)d caracteres especiales.",
            self.min_length
        ) % {'min_length': self.min_length}


class PasswordValidatorUpperCharacters:

    """
    Validate whether the password is of a minimum length upper characters.
    """

    def __init__(self, min_length=1):
        self.min_length = min_length

    def validate(self, password, user=None):
        # lambda s: any(x.isupper() for x in s)
        if not any(char.isupper() for char in password):
            raise ValidationError(
                _('Esta contraseña debe contener al menos %(min_length)d caracteres en mayuscula.') % {'min_length': self.min_length})

    def get_help_text(self):
        return ngettext(
            "Su contraseña debe contener al menos %(min_length)d caracteres especiales.",
            "Su contraseña debe contener al menos %(min_length)d caracteres especiales.",
            self.min_length
        ) % {'min_length': self.min_length}
