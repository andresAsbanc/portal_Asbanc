from app.commons.fields import RichTextUploadingYoutubeField
from upload_validator import FileTypeValidator
from app.commons.models import AbstractSEO
from app.commons.constants import ACTIVE, GROUP_CHOICES
from django.db import models
from app.commons.validators import ImageDimensionsValidator


class OurAssociations(AbstractSEO):
    sub_title = models.TextField(
        verbose_name=u'Sub Título',
        null=True,
        blank=True
    )

    image = models.FileField(
        verbose_name=u'Imagen Principal',
        upload_to='our_asociations/main',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=1524, height=756)],
        help_text='El ancho debe ser 1524px y la altura 756px, los formatos permitidos son JPG Y PNG'
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto Principal',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"Nuestra Asociación {self.id}"

    class Meta:
        verbose_name = u'Conoce ASBANC'
        verbose_name_plural = u'Conoce ASBANC'


class Beginning(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/beginning',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=100, height=100)],
        help_text='El ancho debe ser 100px y la altura 100px,los formatos permitidos son JPG Y PNG'
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )
    # ['image/jpeg', 'image/png', 'image/gif', 'application/pdf', 'application/msword',
    #                                'application/vnd.ms-excel']
    file = models.FileField(
        verbose_name=u'Archivo',
        upload_to='beginning/file',
        validators=[
            FileTypeValidator(
                allowed_types=['application/pdf', ]),
        ],
        help_text=u'los formatos permitidos son PDF',
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Principios {self.id}"

    class Meta:
        verbose_name = u'Principios'
        verbose_name_plural = u'Principios'


class OurAssociationsExtra(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Acuerdo Ético Título'
    )

    image = models.FileField(
        verbose_name=u'Acuerdo Ético Imagen',
        upload_to='our_asociations/beginning',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=100, height=100)],
        help_text='El ancho debe ser 100px y la altura 100px,los formatos permitidos son JPG Y PNG'
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Acuerdo Ético Texto',
        blank=True,
        null=True,
    )

    # url = models.URLField(
    #     verbose_name=u' Acuerdo Ético URL'
    # )

    file = models.FileField(
        verbose_name=u'Acuerdo Ético Archivo',
        upload_to='our_asociations/extra/file',
        validators=[
            FileTypeValidator(
                allowed_types=['application/pdf', ]),
        ],
        help_text=u'los formatos permitidos son PDF',
    )

    def __str__(self):
        return f"Nuestra Asociación {self.id}"

    class Meta:
        verbose_name = u'Nuestra Asociación'
        verbose_name_plural = u'Nuestra Asociación'


class Associations(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Nombre'
    )

    description = RichTextUploadingYoutubeField(
        verbose_name=u'Descripción'
    )

    def __str__(self):
        return f"Asociación {self.id}"

    class Meta:
        verbose_name = u'Asociación'
        verbose_name_plural = u'Asociación'


class ListAssociations(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Nombre'
    )

    group = models.CharField(
        verbose_name=u'Grupos',
        choices=GROUP_CHOICES,
        default=ACTIVE,
        max_length=10
    )

    logo = models.FileField(
        verbose_name=u'Logo',
        upload_to='our_asociations/list_associations',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=200, height=60)
        ],
        help_text='El ancho debe ser 200px y la altura 60px'
    )

    url = models.URLField(
        verbose_name=u' Acuerdo Ético URL'
    )

    def __str__(self):
        return f"Nuestra Asociación {self.id}"

    class Meta:
        verbose_name = u'Lista Asociación'
        verbose_name_plural = u'Lista Asociación'


class OurHistories(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    year = models.CharField(
        verbose_name=u'Año',
        max_length=4
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto'
    )

    image = models.FileField(
        verbose_name=u'Fondo',
        upload_to='our_asociations/our_histories/image',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=1920, height=768)
        ],
        help_text='El ancho debe ser 1920px y la altura 768px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.year}'

    class Meta:
        verbose_name = u'Nuestra Historia ↑ ↓'
        verbose_name_plural = u'Nuestra Historia ↑ ↓'
        ordering = ['my_order']


class OurMemories(models.Model):
    our_associations = models.ForeignKey(
        OurAssociations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    file = models.FileField(
        verbose_name=u'Link de Descarga',
        upload_to='our_asociations/our_memory/file',
        validators=[
            FileTypeValidator(
                allowed_types=['application/pdf', ]),
        ],
        help_text=u'los formatos permitidos son PDF',
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/our_memory/image',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=183, height=240)],
        help_text='El ancho debe ser 183px y la altura 240px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Nuestra Historia ↑ ↓'
        verbose_name_plural = u'Nuestra Historia ↑ ↓'
        ordering = ['my_order']


class Regulations(AbstractSEO):
    new_title = models.TextField(
        verbose_name=u'Principales normas - Título'
    )

    new_text = RichTextUploadingYoutubeField(
        verbose_name=u'Principales normas - Texto',
        blank=True,
        null=True,
    )

    old_title = models.TextField(
        verbose_name=u'Anteriores Leyes - Título'
    )

    old_text = RichTextUploadingYoutubeField(
        verbose_name=u'Anteriores Leyes - Texto',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f'{self.new_title}'

    class Meta:
        verbose_name = u'Regulación'
        verbose_name_plural = u'Regulación'


class ListRegulations(models.Model):
    regulation = models.ForeignKey(
        Regulations,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/list_regulation',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=150, height=150)
        ],
        help_text='El ancho debe ser 150px y la altura 150px, los formatos permitidos son JPG Y PNG'
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Lista Regulaciones'
        verbose_name_plural = u'Lista Regulaciones'
        ordering = ['my_order']


class UnionActivities(AbstractSEO):
    title_committee_strategy = models.TextField(
        verbose_name=u'Comités estratégicos - Título'
    )

    title_good_practices = models.TextField(
        verbose_name=u'Código Buenas Pract. - Título'
    )

    text_good_practices = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    # file_good_practices = models.FileField(
    #     verbose_name=u'Código Buenas Pract. - Descarga',
    #     upload_to='our_asociations/union_activities',
    #     validators=[FileTypeValidator(
    #         allowed_types=['application/pdf', 'application/msword']
    #     )],
    #     help_text=u'los formatos permitidos son PDF',
    # )

    file_good_practices = models.URLField(
        verbose_name=u'Código Buenas Pract. - Descarga'
    )

    title_manager = models.TextField(
        verbose_name=u'Gerentes - Título'
    )

    title_covenants_peru = models.TextField(
        verbose_name=u'Convenios en Perú - Título'
    )

    title_covenants_external = models.TextField(
        verbose_name=u'Convenios Internacionales- Título'
    )

    def __str__(self):
        return f'{self.title_committee_strategy}'

    class Meta:
        verbose_name = u'Actividad Gremial'
        verbose_name_plural = u'Actividad Gremial'


class ListCommitteeStrategy(models.Model):
    union_activities = models.ForeignKey(
        UnionActivities,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/list_committe_strategy',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=100, height=100)
        ],
        help_text='El ancho debe ser 100px y la altura 100px, los formatos permitidos son JPG Y PNG'
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    group = RichTextUploadingYoutubeField(
        verbose_name=u'Grupos de trabajo',
        blank=True,
        null=True,
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Actividad Gremial'
        verbose_name_plural = u'Actividad Gremial'
        ordering = ['my_order']


class ListManager(models.Model):
    union_activities = models.ForeignKey(
        UnionActivities,
        on_delete=models.PROTECT
    )

    name = models.TextField(
        verbose_name=u'Nombre Completo'
    )

    ubication = models.TextField(
        verbose_name=u'Puesto'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/list_manager',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=160, height=160)
        ],
        help_text='El ancho debe ser 160px y la altura 160px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Lista Gerentes'
        verbose_name_plural = u'Lista Gerentes'
        ordering = ['my_order']


class ListCovenantsPeru(models.Model):
    union_activities = models.ForeignKey(
        UnionActivities,
        on_delete=models.PROTECT
    )

    entity = models.TextField(
        verbose_name=u'Entidad'
    )

    text = models.TextField(
        verbose_name=u'Texto'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/list_covenants_peru',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=110, height=132)
        ],
        help_text='El ancho debe ser 110px y la altura 132px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.entity}'

    class Meta:
        verbose_name = u'Lista Gerentes'
        verbose_name_plural = u'Lista Gerentes'
        ordering = ['my_order']


class ListCovenantsExternal(models.Model):
    union_activities = models.ForeignKey(
        UnionActivities,
        on_delete=models.PROTECT
    )

    entity = models.TextField(
        verbose_name=u'Entidad'
    )

    text = models.TextField(
        verbose_name=u'Texto'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='our_asociations/list_covenants_external',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=110, height=132)
        ],
        help_text='El ancho debe ser 110px y la altura 132px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.entity}'

    class Meta:
        verbose_name = u'Lista Gerentes'
        verbose_name_plural = u'Lista Gerentes'
        ordering = ['my_order']
