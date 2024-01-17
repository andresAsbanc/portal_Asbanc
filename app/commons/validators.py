from django.core.exceptions import ValidationError
from django.core.files.images import get_image_dimensions
from django.utils.translation import ugettext_lazy as _
from django.utils.deconstruct import deconstructible


@deconstructible
class ImageDimensionsValidator:
    """ImageField dimensions validator."""

    def __init__(self, width=None, height=None, min_width=None, max_width=None, min_height=None, max_height=None):
        """
        Constructor

        Args:
            width (int): exact width
            height (int): exact height
            min_width (int): minimum width
            min_height (int): minimum height
            max_width (int): maximum width
            max_height (int): maximum height
        """

        self.width = width
        self.height = height
        self.min_width = min_width
        self.max_width = max_width
        self.min_height = min_height
        self.max_height = max_height

    def __call__(self, image):
        w, h = get_image_dimensions(image)

        if self.width is not None and w != self.width:
            raise ValidationError(
                _('%(title)s ancho debe ser %(width)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'width': self.width
                }
            )

        if self.height is not None and h != self.height:
            raise ValidationError(
                _('%(title)s alto debe ser %(height)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'height': self.height
                }
            )

        if self.min_width is not None and w < self.min_width:
            raise ValidationError(
                _('%(title)s minimum width must be %(width)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'width': self.min_width
                }
            )

        if self.min_height is not None and h < self.min_height:
            raise ValidationError(
                _('%(title)s minimum height must be %(height)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'height': self.min_height
                }
            )

        if self.max_width is not None and w > self.max_width:
            raise ValidationError(
                _('%(title)s maximum width must be %(width)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'width': self.max_width
                }
            )

        if self.max_height is not None and h > self.max_height:
            raise ValidationError(
                _('%(title)s maximum height must be %(height)dpx.') % {
                    'title': image.field.verbose_name.title() if image.__dict__.get('field') else 'Archivo',
                    'height': self.max_height
                }
            )
