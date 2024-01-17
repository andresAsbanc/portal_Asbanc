from app.commons.models import AbstractSEO
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from app.commons.constants import ACTIVE

class AbstractSEOView(APIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get(self, request):
        search = request.GET.get('search', '')

        a, b = 'áéíóúüñÁÉÍÓÚÜÑ', 'aeiouunAEIOUUN'
        trans = str.maketrans(a, b)
        abstract_seo = AbstractSEO.objects.select_subclasses()
        abstract_seo = [abs_seo for abs_seo in abstract_seo if
                           abs_seo._meta.model_name in ('services', 'event', 'webinar', 'new')]
        abstract_seo = [abs_seo for abs_seo in abstract_seo if abs_seo.is_active in [ACTIVE, True]]
        abstract_seo_id = [abs_seo for abs_seo in abstract_seo if
                           abs_seo.title.lower().translate(trans).__contains__(search.lower().translate(trans)) or
                           abs_seo.description.lower().translate(trans).__contains__(search.lower().translate(trans))
                           ]

        response = list()
        for abs_seo in abstract_seo_id:
            origin = abs_seo._meta.model_name
            content = ''
            if origin == 'services':
                content = abs_seo.description
            elif origin == 'new':
                content = abs_seo.description
            elif origin == 'event':
                content = abs_seo.description
            elif origin == 'webinar':
                content = abs_seo.description

            response.append({
                'name': abs_seo.title,
                'content': content,
                'origin': origin,
                'seo_url': abs_seo.seo_url
            })

        return Response(response)
