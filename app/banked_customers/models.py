from app.commons.models import (AbstractSEO, AbstractTheme, AbstractSubTheme, AbstractTips, AbstractContentText,
                                AbstractContentGallery, AbstractContentImage, AbstractContentVideo,
                                AbstractContentTextImage, AbstractContentTextVideo, AbstractContentImageText,
                                AbstractContentVideoText)
from django.db import models


class ThemesBanked(AbstractTheme):
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        verbose_name = u'Temas'
        verbose_name_plural = u'Temas'
        ordering = ['my_order']


class SubThemeBanked(AbstractSubTheme):
    theme = models.ForeignKey(
        ThemesBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        verbose_name = u'Sub Tema'
        verbose_name_plural = u'Sub Tema'
        ordering = ['my_order']


# class TipsBanked(AbstractSEO, AbstractTips):
class TipsBanked(AbstractTips):
    class Meta:
        verbose_name = u'Consejos'
        verbose_name_plural = u'Consejos'


class ContentTextFirstBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextSecondBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextThirdBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextFourthBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextFifthBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextSixthBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextSeventhBanked(AbstractContentText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentGalleryFirstBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGallerySecondBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryThirdBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFourthBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFifthBanked(AbstractContentGallery):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentImageBanked(AbstractContentImage):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentVideoBanked(AbstractContentVideo):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextImageFirstBanked(AbstractContentTextImage):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextImageSecondBanked(AbstractContentTextImage):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentTextVideoBanked(AbstractContentTextVideo):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentImageTextBanked(AbstractContentImageText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )


class ContentVideoTextBanked(AbstractContentVideoText):
    tips = models.ForeignKey(
        TipsBanked,
        on_delete=models.CASCADE
    )
