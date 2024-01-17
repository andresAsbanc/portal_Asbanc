from app.commons.models import (AbstractSEO, AbstractTheme, AbstractSubTheme, AbstractTips, AbstractContentText,
                                AbstractContentGallery, AbstractContentImage, AbstractContentVideo,
                                AbstractContentTextImage, AbstractContentTextVideo, AbstractContentImageText,
                                AbstractContentVideoText)
from django.db import models


class ThemesNoBanked(AbstractTheme):
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        verbose_name = u'Temas'
        verbose_name_plural = u'Temas'
        ordering = ['my_order']


class SubThemeNoBanked(AbstractSubTheme):
    theme = models.ForeignKey(
        ThemesNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        verbose_name = u'Sub Tema'
        verbose_name_plural = u'Sub Tema'
        ordering = ['my_order']


# class TipsNoBanked(AbstractSEO, AbstractTips):
class TipsNoBanked(AbstractTips):
    class Meta:
        verbose_name = u'Consejos'
        verbose_name_plural = u'Consejos'


class ContentTextFirstNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextSecondNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextThirdNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextFourthNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextFifthNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextSixthNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextSeventhNoBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentGalleryFirstNoBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGallerySecondNoBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryThirdNoBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFourthNoBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFifthNoBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentImageNoBanked(AbstractContentImage):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentVideoNoBanked(AbstractContentVideo):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextImageFirstNoBanked(AbstractContentTextImage):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextImageSecondNoBanked(AbstractContentTextImage):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentTextVideoNoBanked(AbstractContentTextVideo):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentImageTextNoBanked(AbstractContentImageText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )


class ContentVideoTextNoBanked(AbstractContentVideoText):
    tips = models.ForeignKey(
        TipsNoBanked,
        on_delete=models.CASCADE
    )
