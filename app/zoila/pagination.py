from rest_framework.pagination import LimitOffsetPagination


class ArticleLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 3
    # max_limit = 3
