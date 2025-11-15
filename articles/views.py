from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema

from .models import Article
from .serializers import (
    ArticleCreateSerializer, 
    ArticleUpdateSerializer, 
    ArticleListSerializer, 
    ArticleDetailSerializer,
    ArticleApproveSerializer,
    ArticleRejectSerializer,
    DashboardStatsSerializer
)
from .services import ArticleService
from article_api.swagger_documentation import *

class ArticleCreateView(APIView):
    @swagger_auto_schema(
        operation_description="Create a new article. For Students: Auto-sets status = pending_review → triggers email to staff. For Staff: Can set status = published directly",
        request_body=article_create_schema,
        responses={201: article_create_response, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = ArticleCreateSerializer(data=request.data)
        if serializer.is_valid():
            # Determine if user is staff based on request data
            is_staff = request.data.get('is_staff', False)
            
            article = ArticleService.create_article(
                serializer.validated_data, 
                is_staff=is_staff
            )
            
            response_serializer = ArticleDetailSerializer(article)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ArticleUpdateView(APIView):
    @swagger_auto_schema(
        operation_description="Update Article (Draft/Submit for Review)",
        request_body=article_update_schema,
        responses={200: article_update_response, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, article_id):
        article = get_object_or_404(Article, id=article_id)
        
        serializer = ArticleUpdateSerializer(data=request.data)
        if serializer.is_valid():
            # Determine if user is staff based on request data
            is_staff = request.data.get('is_staff', False)
            
            updated_article = ArticleService.update_article(
                article_id, 
                serializer.validated_data, 
                is_staff=is_staff
            )
            
            if updated_article:
                response_serializer = ArticleDetailSerializer(updated_article)
                return Response(response_serializer.data)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ArticleDetailView(APIView):
    @swagger_auto_schema(
        operation_description="Get Single Article",
        responses={200: article_detail_response, 404: 'Not Found'}
    )
    def get(self, request, article_id):
        article = get_object_or_404(Article, id=article_id)
        serializer = ArticleDetailSerializer(article)
        return Response(serializer.data)

class ArticleListView(APIView):
    @swagger_auto_schema(
        operation_description="Get Articles (Filter by Status/Author). Query Params: ?status=pending_review (for staff dashboard), ?status=published (for public view), ?author_id=user-123 (for user dashboard), ?limit=10&offset=0 (pagination), ?category=Technology (filter by category)",
        responses={200: article_list_response}
    )
    def get(self, request):
        # Get query parameters
        status_filter = request.GET.get('status')
        author_id = request.GET.get('author_id')
        category = request.GET.get('category')
        limit = int(request.GET.get('limit', 10))
        offset = int(request.GET.get('offset', 0))
        business_id = request.GET.get('business_id', 'default_business')
        
        filters = {
            'status': status_filter,
            'author_id': author_id,
            'category': category,
            'business_id': business_id
        }
        
        articles = ArticleService.get_articles(filters)
        
        # Pagination
        paginator = Paginator(articles, limit)
        page_number = (offset // limit) + 1
        page_obj = paginator.get_page(page_number)
        
        serializer = ArticleListSerializer(page_obj, many=True)
        
        return Response({
            'data': serializer.data,
            'total': paginator.count,
            'page': page_number,
            'limit': limit
        })

class ArticleApproveView(APIView):
    @swagger_auto_schema(
        operation_description="Approve Student Article (Staff Only)",
        request_body=approve_schema,
        responses={200: approve_response, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, article_id):
        serializer = ArticleApproveSerializer(data=request.data)
        if serializer.is_valid():
            approved_article = ArticleService.approve_article(
                article_id,
                serializer.validated_data['approved_by'],
                serializer.validated_data['approved_by_name'],
                serializer.validated_data.get('notes')
            )
            
            if approved_article:
                # Return only the specified fields for approve response
                return Response({
                    'id': str(approved_article.id),
                    'status': approved_article.status,
                    'published_at': approved_article.published_at,
                    'approved_by': approved_article.approved_by,
                    'approved_by_name': approved_article.approved_by_name,
                    'updated_at': approved_article.updated_at
                })
            
            return Response(
                {'error': 'Article not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ArticleRejectView(APIView):
    @swagger_auto_schema(
        operation_description="Reject Student Article (Staff Only)",
        request_body=reject_schema,
        responses={200: reject_response, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, article_id):
        serializer = ArticleRejectSerializer(data=request.data)
        if serializer.is_valid():
            rejected_article = ArticleService.reject_article(
                article_id,
                serializer.validated_data['rejected_by'],
                serializer.validated_data['rejected_by_name'],
                serializer.validated_data['rejection_reason']
            )
            
            if rejected_article:
                # Return only the specified fields for reject response
                return Response({
                    'id': str(rejected_article.id),
                    'status': rejected_article.status,
                    'rejection_reason': rejected_article.rejection_reason,
                    'rejected_at': rejected_article.rejected_at,
                    'rejected_by': rejected_article.rejected_by,
                    'rejected_by_name': rejected_article.rejected_by_name,
                    'updated_at': rejected_article.updated_at
                })
            
            return Response(
                {'error': 'Article not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DashboardStatsView(APIView):
    @swagger_auto_schema(
        operation_description="Get Dashboard Stats (Staff Only)",
        responses={200: dashboard_stats_response}
    )
    def get(self, request):
        business_id = request.GET.get('business_id', 'default_business')
        stats = ArticleService.get_dashboard_stats(business_id)
        
        serializer = DashboardStatsSerializer(stats)
        return Response(serializer.data)