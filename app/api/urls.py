from django.urls import path
from app.data_cnif.api.views import  GenerarReporteCNIF_CSV, GenerarReporteCNIF_Excel, IndicatorChartList, IndicatorChartListYears, IndicatorChartMapView, IndicatorChartView, IndicatorsByTopicListView, IndicatorsDimensionFilters1ListView, IndicatorsDimensionFilters2ListView, IndicatorsDimensionsListView, IndicatorsFrequencyListView, IndicatorsListView, SendContactEmail, SubTopicListView, SubTopicsByTopicListView, TopicListView
from app.foro.api.views import CreatePostFileAPIView, ListAllPostCategoriesAPIView, ListPostAPIView, CreatePostAPIView, DetailPostAPIView, CreateCommentAPIView, \
    DetailCommentAPIView, CreateCommentBySlugAPIView, ListCommentAPIView, ListAllCommentAPIView, \
    ListCommentBySlugAPIView, AddLikeToPostAPIView, AddLikeToCommentAPIView, ListPostFiltersAPIView, ListPostsInfoAPIView
from app.ourassociations.api.views import AboutListViews, RegulationsListViews, UnionActivitiesViews
from app.service.api.views import TypeListViews, ServicesListViews, ContactsCreateView
from app.banked_customers.api.views import ThemeBankedListView, SubThemeBankedListView, TipsBankedListView
from app.no_banked_customers.api.views import ThemeNoBankedListView, SubThemeNoBankedListView, TipsNoBankedListView
from app.stadisticts.api.views import (RatesListView, TrimesterReportsListView, ListReportsListView,
                                       BankingReportsListView, ListBankingReportsListView)
from app.mediacontents.api.views import (WebinarListView, EventWebinarListView, MediaContentListView, ThemeListView,
                                         NewListView, EventListView, EventRegisterView)
from app.cms.api.views import (HomeView, ContactView, OtherPageView, GlossaryView, FaqView, PrivatePolicyView,
                               TermConditionsView, RateSimulationsView, HeaderFooterView, GlossaryStartWithView, SocialMediaIconsView)

from app.extra.api.views import ComplaintBookListView, SEOListView, ComplaintBookListFileView
from app.commons.api.views import AbstractSEOView
from app.zoila.api.views import DetailZoylaArticleAPIView, ListZoylaArticlesAPIView

app_name = 'api'

urlpatterns = [
    # OurAssociation
    path('about/', AboutListViews.as_view(), name='about-listview'),
    path('regulation/', RegulationsListViews.as_view(), name='regulation-listview'),
    path('union-activitie/', UnionActivitiesViews.as_view(), name='union-activitie-listview'),

    # Services
    path('type/', TypeListViews.as_view(), name='type-listview'),
    path('service/', ServicesListViews.as_view(), name='service-listview'),
    path('contacts/', ContactsCreateView.as_view(), name='contacts-createview'),

    # Banked Customer
    path('banked/theme/', ThemeBankedListView.as_view(), name='banked-theme-listview'),
    path('banked/sub-theme/', SubThemeBankedListView.as_view(), name='banked-sub-theme-listview'),
    path('banked/tips/', TipsBankedListView.as_view(), name='banked-tips-listview'),

    # No Banked Customer
    path('no-banked/theme/', ThemeNoBankedListView.as_view(), name='no-banked-theme-listview'),
    path('no-banked/sub-theme/', SubThemeNoBankedListView.as_view(), name='no-banked-sub-theme-listview'),
    path('no-banked/tips/', TipsNoBankedListView.as_view(), name='no-banked-tips-listview'),

    # Stadisticts
    path('rate/', RatesListView.as_view(), name='rate-listview'),
    path('trimester-reports/', TrimesterReportsListView.as_view(), name='trimester-reports-listview'),
    path('trimester-list-reports/', ListReportsListView.as_view(), name='trimester-list-reports-listview'),
    path('banking-reports/', BankingReportsListView.as_view(), name='banking-reports-listview'),
    path('list-banking-reports/', ListBankingReportsListView.as_view(), name='list-banking-reports-listview'),

    # EventsNews
    path('webinars/', WebinarListView.as_view(), name='webinars-listview'),
    path('event-webinars/', EventWebinarListView.as_view(), name='event-webinas-listview'),
    path('media-content/', MediaContentListView.as_view(), name='media-content-listview'),
    path('webinars-events/theme/', ThemeListView.as_view(), name='webinars-events-theme-listview'),
    path('news/', NewListView.as_view(), name='news-listview'),
    path('events/', EventListView.as_view(), name='events-listview'),
    path('event-register/', EventRegisterView.as_view(), name='event-register-listview'),

    # Cms
    path('home/', HomeView.as_view(), name='home-view'),
    path('contact/', ContactView.as_view(), name='contact-view'),
    path('other-pages/', OtherPageView.as_view(), name='other-view'),
    path('glossary/', GlossaryView.as_view(), name='glossary-view'),
    path('glossary/start-with/', GlossaryStartWithView.as_view(), name='glossary-start-with-view'),
    path('faq/', FaqView.as_view(), name='faq-view'),
    path('private-policy/', PrivatePolicyView.as_view(), name='private-policy-view'),
    path('term-condition/', TermConditionsView.as_view(), name='term-condition-view'),
    path('rate-simulation/', RateSimulationsView.as_view(), name='rate-simulation-view'),
    path('socialmediaicons/', SocialMediaIconsView.as_view(), name='socialmediaicons-view'),

    # ComplaintBook
    path('complain-book/', ComplaintBookListView.as_view(), name='complain-book-view'),
    path('complain-book/file/<str:filename>/<str:uuid>/', ComplaintBookListFileView.as_view(), name='complain-book-file-view'),
  
    

    # SEO
    path('seo/', SEOListView.as_view(), name='seo-view'),

    # Header Footer
    path('header-footer/', HeaderFooterView.as_view(), name='header-footer-view'),

    # Search
    path('search-box/', AbstractSEOView.as_view(), name='search-list_view'),


    # DATA CNIF | TOPICS - SUBTOPICS
    path('cnif/topics/', TopicListView.as_view(), name='topic-view'),
    path('cnif/topics/<int:id>/', SubTopicsByTopicListView.as_view(), name='topic-view-by-id'),
    path('cnif/subtopics/', SubTopicListView.as_view(), name='subtopic-view'),

    # DATA CNIF | INDICADORES
    path('cnif/indicators/', IndicatorsListView.as_view(), name='indicators-view'),
     
    path('cnif/indicators/<int:id>/', IndicatorsByTopicListView.as_view(), name='indicators_by_id_view'),
    path('cnif/indicators/<int:id>/dimensions', IndicatorsDimensionsListView.as_view(), name='indicators_dimensions_views'),
    path('cnif/indicators/<int:id>/frequencies', IndicatorsFrequencyListView.as_view(), name='indicators_frequency_views'),
    path('cnif/indicators/<int:id>/dimensions/<int:dimension>/filters1', IndicatorsDimensionFilters1ListView.as_view(), name='indicators_dimensions_filters1_views'),
    path('cnif/indicators/<int:id>/dimensions/<int:dimension>/filters2', IndicatorsDimensionFilters2ListView.as_view(), name='indicators_dimensions_filters2_views'),
    
    path('cnif/indicators/<int:id>/chart', IndicatorChartView.as_view(), name='indicators-chart-view'),
    path('cnif/indicators/<int:id>/chartMap', IndicatorChartMapView.as_view(), name='indicators-chart-view'),
    path('cnif/indicators/<int:id>/list', IndicatorChartList.as_view(), name='indicators-list-view'),
    path('cnif/indicators/<int:id>/chartListYears', IndicatorChartListYears.as_view(), name='indicators-list-view'),
    path('cnif/indicators/<int:id>/report/excel', GenerarReporteCNIF_Excel.as_view(), name='indicators-report-excel'),
    path('cnif/indicators/<int:id>/report/csv', GenerarReporteCNIF_CSV.as_view(), name='indicators-report-csv'),

 
    path('cnif/contact/', SendContactEmail.as_view(), name='send_email'),

    # Foro - REST endpoint
    #path('posts/', ListPostAPIView.as_view(), name="post_list_view"),
    path('posts/', ListPostFiltersAPIView.as_view(), name="post_list_filters_view"),
    path('posts/<str:slug>/', DetailPostAPIView.as_view(), name="post_detail_view"),
    #path('posts/create/', CreatePostAPIView.as_view(), name="post_create_view"),
    #path('posts/create', CreatePostAPIView.as_view(), name="post_create_view"),
    path('posts/create/file/', CreatePostFileAPIView.as_view(), name="post_create_view_file"),
    

    path("posts/comments/", ListAllCommentAPIView.as_view(), name="list_all_comments"),
    path("posts/<int:id_>/comments/", ListCommentAPIView.as_view(), name="list_post_comments"),
    path("posts/<str:slug>/comments/", ListCommentBySlugAPIView.as_view(), name="list_post_comments_by_slug"),
    path("posts/<int:id_>/comments/create/", CreateCommentAPIView.as_view(), name="create_comment"),
    path("posts/<str:slug>/comments/create/", CreateCommentBySlugAPIView.as_view(), name="create_comment_by_slug"),
    path("posts/<str:slug>/comments/<int:id>/", DetailCommentAPIView.as_view(), name="comment_detail"),
    path('posts/<int:id_>/add_like/', AddLikeToPostAPIView.as_view(), name="post_add-like_view"),
    path('posts/comments/<int:id_>/add_like/', AddLikeToCommentAPIView.as_view(), name="post_add_comment_like_view"),

    path("posts/categories", ListAllPostCategoriesAPIView.as_view(), name="list_all_post_categories"),
    path("posts/summary", ListPostsInfoAPIView.as_view(), name="list_posts_summary_info"),
    path('posts/summary', ListPostsInfoAPIView.as_view(), name='contact-view'),
    
    # Zoila - REST endpoint
    path('zoyla/articles/', ListZoylaArticlesAPIView.as_view(), name="zoyla_article_list_view"),
    path('zoyla/articles/<str:slug>/', DetailZoylaArticleAPIView.as_view(), name="zoyla_article_detail_view"), 
]
