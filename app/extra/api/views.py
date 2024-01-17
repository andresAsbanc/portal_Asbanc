from app.extra.models import ComplaintBook, SEO, ComplaintBookFile
from rest_framework.views import APIView
from .serializers import ComplaintBookSerializer, SEOSerializer
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser, FileUploadParser
from rest_framework.views import APIView
import json


class SEOListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = SEO.objects.all()
    serializer_class = SEOSerializer


class ComplaintBookListFileView(APIView):
    parser_classes = [FileUploadParser]

    def post(self, request, filename, uuid, format=None):
        file_obj = request.data['file']
        status = 500
        try:
            complain_book = ComplaintBook.objects.filter(uuid=uuid)
            if complain_book.exists():
                ComplaintBookFile.objects.create(complain_book=complain_book.last(), file=file_obj)
                status = 204
        except Exception as e:
            print(e)

        return Response(status=status)


class ComplaintBookListView(APIView):
    permission_classes = ()
    queryset = ComplaintBook.objects.all()
    allowed_methods = ['POST']

    def post(self, request):
        data = json.loads(request.body)
        serialize = ComplaintBookSerializer(data=data)
        complaint_book = None
        if serialize.is_valid():
            complaint_book = serialize.save()
        else:
            # TODO delete errors fields
            return Response({'complaint_book': complaint_book, 'status_code': 500, 'errors': serialize.errors})

        return Response({'complaint_book': complaint_book.id, 'status_code': 200, 'uuid': complaint_book.uuid})
