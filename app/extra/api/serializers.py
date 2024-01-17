from rest_framework import serializers
from app.extra.models import ComplaintBook, Email, SEO
from app.cms.models import OtherPagesReclamations
from django.urls import reverse
from app.extra.template.mail_body import ComplaintBookBodyEmail
from django.conf import settings


class SEOSerializer(serializers.ModelSerializer):
    class Meta:
        model = SEO
        fields = "__all__"


class ComplaintBookSerializer(serializers.ModelSerializer):

    def validate(self, data):
        is_a_business = data.get('is_a_business')
        ruc = data.get('ruc')
        business_name = data.get('business_name')
        if is_a_business is True:
            if (ruc == '' or ruc is None) or (business_name == '' or business_name is None):
                raise serializers.ValidationError('error')
        return data

    def create(self, validated_data):

        complain_book = ComplaintBook.objects.create(**validated_data)
        email_to = OtherPagesReclamations.objects.last().email
        link_to_redirect = f"{settings.BASE_URL}{reverse('admin:extra_complaintbook_change', args=(complain_book.id,))}"
        business_data = f'De la empresa {validated_data.get("business_name")}' if validated_data.get(
            "is_a_business") else ""
        phone = ''
        if validated_data.get("phone"):
            phone = f'<p>Télefono: {validated_data.get("phone")}</p>'\
                    f'<p>Celular: {validated_data.get("mobile")}, Operador: {validated_data.get("mobile_type")}</p>'
        else:
            phone = f'<p>Celular: {validated_data.get("mobile")}, Operador: {validated_data.get("mobile_type")}</p>'

        Email.objects.create(
            type=Email.COMPLAINTS_BOOK,
            email_to=email_to,
            subject=f'Se ha ingresado el reclamo #{complain_book.id}',
            data='<div class="container">' \
                 f'<p>Se ha registrado un nuevo reclamo: <a href="{link_to_redirect}">Ingresar a Registro</a></p>' \
                 f'<p>A nombre de {validated_data.get("name")} {validated_data.get("first_last_name")} {validated_data.get("second_last_name")}, identificado con {validated_data.get("document_type") if validated_data.get("document_type") != ComplaintBook.PASSPORT else "PASAPORTE"} - {validated_data.get("document_number")}</p>' \
                 '<p></p>' \
                 f'<p>{business_data}</p>' \
                 '<p></p>' \
                 f'<p>Email: {validated_data.get("email")}</p>' \
                 f'{phone}'\
                 '<p></p>' \
                 '<p><strong>Motivo de Reclamo:<strong\></p>' \
                 f'<p>Servicio: {validated_data.get("service")}</p>' \
                 f'<p>Detalle: {validated_data.get("detail")}</p>' \
                 '</div>'
        )
        subject_message = 'Queja' if validated_data.get("is_complaint") is True else 'Reclamo'
        Email.objects.create(
            type=Email.COMPLAINTS_BOOK,
            email_to=validated_data.get("email"),
            subject=f'Hemos recibido tu {subject_message}',
            data=ComplaintBookBodyEmail(
                username=f'{validated_data.get("name")}',
                type_event=subject_message,
                identifier=complain_book.id,
                register_date=complain_book.created_at.strftime("%d/%m/%Y"),
                service=validated_data.get("service"),
                detail=validated_data.get("detail"),
                email_user=validated_data.get("email")
            )
        )

        return complain_book

    class Meta:
        model = ComplaintBook
        fields = "__all__"
