import os
from django.http import HttpResponse, JsonResponse
import openpyxl
from openpyxl.writer.excel import save_virtual_workbook
import csv
 
from app.data_cnif.models import DimensionIndicator, Indicator, Subtopic, Topic
from app.extra.mailer import SendMail
from django.conf import settings
from .serializers import  DimensionDistinctSerializer, DimensionFilterDistinctSerializer, DimensionIndicatorChartListYearsSerializer, DimensionIndicatorChartMapSerializer, DimensionIndicatorChartSerializer, DimensionIndicatorSerializer, DimensionSerializer, FrequencyDistinctSerializer, IndicatorSerializer, IndicatorSubtopicSerializer, SubTopicSerializer, TopicSerializer 
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly 
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.db.models import F
from rest_framework import status
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.db import models, connection
from rest_framework.status import HTTP_200_OK
from django.core.mail import send_mail
from django.http import JsonResponse
from rest_framework.views import APIView
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.template.loader import get_template
from django.db.models import Max
from django.db.models.functions import ExtractYear

class TopicListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Topic.objects.all().order_by('name')
    serializer_class = TopicSerializer


class SubTopicsByTopicListView(generics.ListAPIView):
    serializer_class = SubTopicSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        topic_id = self.kwargs['id']
   
        return Subtopic.objects.filter(id=topic_id)

class SubTopicListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Subtopic.objects.all().order_by('name')
    serializer_class = SubTopicSerializer


class IndicatorsListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    
    serializer_class = IndicatorSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    def get_queryset(self):
        id = self.request.GET.get('id')
        queryset = Indicator.objects.all()
        if id:
            queryset = queryset.filter(id=id)

        return queryset
 

class IndicatorsByTopicListView(generics.ListAPIView):
    serializer_class = IndicatorSubtopicSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Indicator.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
    def get_queryset(self):
        topic_id = self.kwargs['id']
        term = self.request.GET.get('term')
        qfilter = Q(id__isnull=False)
        
        a, b = 'áéíóúüñÁÉÍÓÚÜÑ', 'aeiouunAEIOUUN'
        trans = str.maketrans(a, b)

        if term:
            if len(term)>= 2:
                term =  term[:-2]
            else:
                
                if len(term)>= 1:
                    term =  term[:-1]
 

            indicator_search = Indicator.objects.filter(qfilter)
            indicator_search_id = [gs.id for gs in indicator_search if
                                  gs.name.lower().translate(trans).__contains__(term.lower().translate(trans))]
            
 
            qfilter.add(Q(id__in=indicator_search_id, ), qfilter.connector)

        qs = Indicator.objects.filter(qfilter)

        if topic_id:
            qs = qs.filter(subtopic__topic__id=topic_id)
        
        qs = qs.select_related('subtopic').order_by('key')

        return qs
    
class IndicatorsDimensionsListView(generics.ListAPIView):
    serializer_class = DimensionDistinctSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        indicator_id = self.kwargs['id']

        qs = DimensionIndicator.objects.filter(indicator__id=indicator_id). \
            values('dimension_id', 'dimension__name').order_by('dimension__name').distinct()

        qs = qs.annotate(name=F('dimension__name')).annotate(id=F('dimension_id'))
     
        return qs

class IndicatorsFrequencyListView(generics.ListAPIView):
    serializer_class = FrequencyDistinctSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        indicator_id = self.kwargs['id']

        qs = DimensionIndicator.objects.filter(indicator__id=indicator_id). \
            values('frecuency_id', 'frecuency__name').order_by('frecuency_id').distinct()

        qs = qs.annotate(name=F('frecuency__name')).annotate(id=F('frecuency_id'))
     
        return qs


class IndicatorsDimensionFilters1ListView(generics.ListAPIView):
    serializer_class = DimensionFilterDistinctSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        indicator_id = self.kwargs['id']
        dimension_id = self.kwargs['dimension']

        qs = DimensionIndicator.objects.filter(indicator__id=indicator_id) \
                                       .filter(dimension__id=dimension_id) \
                                       .values('valueindicator01').distinct()
        qs = qs.annotate(name=F('valueindicator01'))

        qs = qs.order_by('valueindicator01')

        return qs


class IndicatorsDimensionFilters2ListView(generics.ListAPIView):
    serializer_class = DimensionFilterDistinctSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        indicator_id = self.kwargs['id']
        dimension_id = self.kwargs['dimension']
        #valueindicator01 = self.request.GET.get('value')

        qs = DimensionIndicator.objects.filter(indicator__id=indicator_id) \
                                       .filter(dimension__id=dimension_id) \
                                       .exclude(valueindicator02="0") \
                                       .exclude(valueindicator02="")  \
                                       .values('valueindicator02').distinct()
        qs = qs.annotate(name=F('valueindicator02'))
        
        qs = qs.order_by('valueindicator02')

        return qs


class IndicatorsPagination(PageNumberPagination):
    page_size_query_param = 'page_size' 

class IndicatorChartView(generics.ListAPIView):
    serializer_class = DimensionIndicatorChartSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    def get_queryset(self,*args, **kwargs):
     
        return obtenerDataIndicadoresRaw(self, *args, **kwargs)
    
class IndicatorChartMapView(generics.ListAPIView):
    serializer_class = DimensionIndicatorChartMapSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    def get_queryset(self,*args, **kwargs):
     
        return obtenerDataIndicadoresGroupRaw(self, *args, **kwargs)
    

class IndicatorChartList(generics.ListAPIView):
    serializer_class = DimensionIndicatorSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    pagination_class = IndicatorsPagination

    def get_queryset(self,*args, **kwargs):
     
        return obtenerDataIndicadores(self, *args, **kwargs)
    

class IndicatorChartListYears(generics.ListAPIView): 
    serializer_class = DimensionIndicatorChartListYearsSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
 
    def get_queryset(self):
     
        indicator_id = self.kwargs['id']
        dimension_id = self.request.GET.get('dimension_id')
        frecuency_id = self.request.GET.get('frecuency_id')
        
        filter1 = self.request.GET.get('filter1')
        filter2 = self.request.GET.get('filter2') 

        qs =  DimensionIndicator.objects \
                .filter(indicator__id=indicator_id) \
                .filter(dimension__id=dimension_id) \
                .filter(frecuency__id=frecuency_id) \
                .select_related('dimension') 
            
        if filter1 != '0':
            qs = qs.filter(valueindicator01=filter1)

        if filter2 != '0':
            qs = qs.filter(valueindicator02=filter2)

        qs = qs.order_by('indicator_date')

        years = qs.annotate(year=ExtractYear('indicator_date')).values_list('year', flat=True).distinct()
        return  years

    

def obtenerDataIndicadores(self,*args, **kwargs):
    indicator_id = self.kwargs['id']
    dimension_id = self.request.GET.get('dimension_id')
    frecuency_id = self.request.GET.get('frecuency_id')
 
    
    filter1 = self.request.GET.get('filter1')
    filter2 = self.request.GET.get('filter2')

    qs =  DimensionIndicator.objects \
                .filter(indicator__id=indicator_id) \
                .filter(dimension__id=dimension_id) \
                .filter(frecuency__id=frecuency_id) \
                .select_related('dimension') 
            
    if filter1 != '0':
        qs = qs.filter(valueindicator01=filter1)

    if filter2 != '0':
        qs = qs.filter(valueindicator02=filter2)

    qs = qs.order_by('indicator_date','dimension__name','valueindicator01','valueindicator02') 
 
    return qs

def obtenerDataIndicadoresGroupRaw(self,*args, **kwargs):
    indicator_id = self.kwargs['id']
    dimension_id = self.request.GET.get('dimension_id')
    frecuency_id = self.request.GET.get('frecuency_id')
    year = self.request.GET.get('year')
    
    filter1 = self.request.GET.get('filter1')
    filter2 = self.request.GET.get('filter2')
    filterType = self.request.GET.get('filterType')

    if year == '0':
         
        qs =  DimensionIndicator.objects \
                .filter(indicator__id=indicator_id) \
                .filter(dimension__id=dimension_id) \
                .filter(frecuency__id=frecuency_id) \
                .select_related('dimension') 
            
        if filter1 != '0':
            qs = qs.filter(valueindicator01=filter1)

        if filter2 != '0':
            qs = qs.filter(valueindicator02=filter2)

        # Calculate the maximum value of 'some_field' within the filtered queryset
        maxDate = qs.aggregate(max_value=Max('indicator_date'))['max_value']
        year = maxDate.year
     
  
    grp_column = "valueindicator01"
    if filterType == '2':
        grp_column = "valueindicator02"

    raw_query = " select ind.id, Indicator = ind.name, Dimension = d.name " \
                " , grp = " +  grp_column + " " \
                " , value = avg(cast (di.value as decimal(10,2))) , year = %s " \
                " from data_cnif_dimensionindicator di " \
                " join data_cnif_dimension d on d.id = di.dimension_id   " \
                " join data_cnif_indicator ind on ind.id = di.indicator_id   " \
                " join data_cnif_frecuency frq on frq.id = di.frecuency_id   " \
                " join dbo.data_cnif_typevalue tv on tv.id = di.typevalue_id  " \
                " where di.indicator_id = %s " \
                " and di.dimension_id = %s  " \
                " and di.frecuency_id = %s " \
                " and year(di.indicator_date) = %s " \
                " and (di.valueindicator01 = %s or %s = '0' ) " \
                " and (di.valueindicator02 = %s or %s = '0' ) " \
                " group by ind.id, ind.name, d.name, " + grp_column + ""\
                " order by grp"
                    
            
    rows = DimensionIndicator.objects.raw_as_qs(raw_query,[year, indicator_id, dimension_id, frecuency_id, year, filter1,filter1, filter2,filter2])
    data = [
                {
                    'id': x[0], 
                    'indicator': x[1], 
                    'dimension': x[2],
                    'group': x[3],
                    'value': x[4],
                    'year': x[5],
                } for x in rows
            ]       
    return data


def obtenerDataIndicadoresRaw(self,*args, **kwargs):
    indicator_id = self.kwargs['id']
    dimension_id = self.request.GET.get('dimension_id')
    frecuency_id = self.request.GET.get('frecuency_id')
 
    
    filter1 = self.request.GET.get('filter1')
    filter2 = self.request.GET.get('filter2')


    raw_query = "select ind.id, Indicator = ind.name, Dimension = d.name " \
                "        , Value = avg(cast (di.value as decimal(10,2))) " \
                "        , Indicator_Date = di.indicator_date " \
                "        , Source = di.source, Frequency = frq.name, Type = tv.name " \
                " from data_cnif_dimensionindicator di " \
                " join data_cnif_dimension d on d.id = di.dimension_id " \
                " join data_cnif_indicator ind on ind.id = di.indicator_id " \
                " join data_cnif_frecuency frq on frq.id = di.frecuency_id " \
                " join dbo.data_cnif_typevalue tv on tv.id = di.typevalue_id " \
                " where di.indicator_id = %s " \
                " and di.dimension_id = %s " \
                " and di.frecuency_id = %s " \
                " and (di.valueindicator01 = %s or %s = '0' ) " \
                " and (di.valueindicator02 = %s or %s = '0' ) " \
                " group by ind.id, ind.name, d.name, di.indicator_date, di.source, frq.name, tv.name, indicator_date " \
                " order by di.indicator_date"
    
    rows = DimensionIndicator.objects.raw_as_qs(raw_query,[indicator_id, dimension_id, frecuency_id, filter1,filter1, filter2,filter2])
 
    data = [
                    {
                        'id': x[0], 
                        'indicator': x[1], 
                        'dimension': x[2],
                        'value': x[3],
                        'indicator_date': x[4],
                        'source': x[5],
                        'frequency': x[6],
                        'type': x[7]
                    } for x in rows]
    return data
    #return qs



class GenerarReporteCNIF_Excel(generics.ListAPIView):
    #permission_classes = (IsAuthenticatedOrReadOnly,)
    permission_classes = ()
    allowed_methods = ['POST']

    def post(self, request, *args, **kwargs):
        try:
            queryset = obtenerDataIndicadores(self, *args, **kwargs)
            serializer_data = DimensionIndicatorSerializer(queryset, many=True).data

            return generate_report_excel(serializer_data)
        except Exception as ex:
        
            return JsonResponse({"data": None,
                                 "code": status.HTTP_500_INTERNAL_SERVER_ERROR},
                                status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class GenerarReporteCNIF_CSV(generics.ListAPIView):
    #permission_classes = (IsAuthenticatedOrReadOnly,)
    permission_classes = ()
    allowed_methods = ['POST']

    def post(self, request, *args, **kwargs):
        try:
            queryset = obtenerDataIndicadores(self, *args, **kwargs)
            serializer_data = DimensionIndicatorSerializer(queryset, many=True).data

            return generate_report_csv(serializer_data)
        except Exception as ex:
        
            return JsonResponse({"data": None,
                                 "code": status.HTTP_500_INTERNAL_SERVER_ERROR},
                                status=status.HTTP_500_INTERNAL_SERVER_ERROR) 

def generate_report_excel(datos):
        route = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        file = f'{route}/static/file/cnif_indicadores_template.xlsx'
        workbook = openpyxl.load_workbook(filename=file)
        worksheet = workbook.active

        row = 3
        for item in datos:
            cell = worksheet.cell(row=row, column=1)
            cell.value = item["indicator"]

            cell = worksheet.cell(row=row, column=2)
            cell.value = item["dimension"]

            cell = worksheet.cell(row=row, column=3)
            cell.value = item["valueindicator01"]

            cell = worksheet.cell(row=row, column=4)
            cell.value = item["valueindicator02"]

            cell = worksheet.cell(row=row, column=5)
            cell.value = item["value"]

            cell = worksheet.cell(row=row, column=6)
            cell.value = item["type"]

            cell = worksheet.cell(row=row, column=7)
            cell.value = item["source"]

            cell = worksheet.cell(row=row, column=8)
            cell.value = item["frequency"]
 
            cell = worksheet.cell(row=row, column=9)
            cell.value = item["date"]
 

            row += 1

        workbook.close()
        response = HttpResponse(content=save_virtual_workbook(workbook),
                                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        response['Content-Disposition'] = 'attachment; filename="cnif_data.xlsx"'

        return response
 

def generate_report_csv(datos):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="cnif_data.csv"'

    # Create a CSV writer
    writer = csv.writer(response)

    # Write header
    writer.writerow(['Indicador', 'Dimensión', 'Filtro 1', 'Filtro 2', 'Valor', 'Tipo', 'Fuente', 'Frecuencia','Fecha'])  # Add your field names here
 
    # Write data rows
    for item in datos:
        writer.writerow([item["indicator"]
                         , item["dimension"]
                         , item["valueindicator01"]
                         , item["valueindicator02"]
                         , item["value"]
                         , item["type"]
                         , item["source"]
                         , item["frequency"]
                         , item["date"]
                        ])  # Add your field values here

    return response


class   SendContactEmail(generics.ListAPIView):
    permission_classes = ()
    allowed_methods = ['POST']

    def post(self, request):
        try:
            data = request.data
          
            name = request.data["name"]   
            email = request.data["email"]
            mobile = request.data["mobile"]   
            motive = request.data["motive"]  
            comment = request.data["comment"]    

            #DATOS CORREO
            subject = "Nuevo Contacto"
            recipient_email = settings.CONTACT_FORM_EMAIL  
    
            #Load the template from the specified folder
            #html_template = get_template('email/compliments.html')
            #html_content = html_template.render()  # Render the HTML template

            html_content = '<div class="container">' \
                    f'<p>Se ha registrado un nuevo contacto: </p>' \
                    '<p></p>' \
                    f'<p><strong>Nombre:</strong> {name}</p>' \
                    f'<p><strong>Email:</strong> {email} </p>' \
                    f'<p><strong>Teléfono:</strong> {mobile} </p>' \
                    f'<p><strong>Motivo:</strong> {motive} </p>' \
                    f'<p><strong>Comentario:</strong> {comment} </p>' \
                    '</div>'

            sendmail = SendMail( 
                    subject=subject,
                    body=html_content,
                    #html_content=html_content,
                    from_email=f'{settings.SENDGRID_EMAIL}',
                    to=recipient_email
            )

            sendmail.send_mail()

            #return JsonResponse({'message': 'Email sent successfully'}) 
            return Response({'status_code': 200})
        
        except Exception as ex:
                
                    return JsonResponse({"data": ex,
                                        "code": status.HTTP_500_INTERNAL_SERVER_ERROR},
                                        status=status.HTTP_500_INTERNAL_SERVER_ERROR)
 