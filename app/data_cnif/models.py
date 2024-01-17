from datetime import datetime
from django.db import models, connection

class Topic(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=100,
        null=True
    )

class Subtopic(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=100,
        null=True
    )

    topic = models.ForeignKey(
        Topic,
        on_delete=models.PROTECT
    )

class Indicator(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    key = models.CharField(
        verbose_name=u'Clave',
        max_length=600,
        null=True
    )

    code = models.CharField(
        verbose_name=u'Codigo',
        max_length=40,
        null=True
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=300,
        null=True
    )

    description = models.TextField(
        verbose_name=u'Descripcion',
        null=True
    )

    subtopic = models.ForeignKey(
        Subtopic,
        on_delete=models.PROTECT
    )

class Dimension(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=150,
        null=True
    )

class Frecuency(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=60,
        null=True
    )

class TypeValue(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=60,
        null=True
    )
 
class DimensionIndicatorManager(models.Manager):
    def raw_as_qs(self, raw_query, params=()):
        """Execute a raw query and return a QuerySet.  The first column in the
        result set must be the id field for the model.
        :type raw_query: str | unicode
        :type params: tuple[T] | dict[str | unicode, T]
        :rtype: django.db.models.query.QuerySet
        """
        cursor = connection.cursor()
        try:
            cursor.execute(raw_query, params)
            
            rows = cursor.fetchall()  # Fetch results
            return rows
   
        finally:
            cursor.close()

class DimensionIndicator(models.Model):
    objects = DimensionIndicatorManager()

    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    dimension = models.ForeignKey(
        Dimension,
        on_delete=models.PROTECT
    )

    indicator = models.ForeignKey(
        Indicator,
        on_delete=models.PROTECT
    )

    frecuency = models.ForeignKey(
        Frecuency,
        on_delete=models.PROTECT
    )

    typevalue = models.ForeignKey(
        TypeValue,
        on_delete=models.PROTECT
    )

    valueindicator01 = models.CharField(
        verbose_name=u'Valor01',
        max_length=60,
        null=True
    )

    valueindicator02 = models.CharField(
        verbose_name=u'Valor02',
        max_length=60,
        null=True
    )

    source = models.CharField(
        verbose_name=u'Fuente',
        max_length=60,
        null=True
    )

    module = models.CharField(
        verbose_name=u'Modulo',
        max_length=300,
        null=True
    )

    indicator_date = models.DateField(
        verbose_name=u'FechaIndicador',
        default=datetime.now
    )

    value = models.DecimalField(
        verbose_name=u'Valor',
        decimal_places=2,
        max_digits=10,
        default=0
    )
