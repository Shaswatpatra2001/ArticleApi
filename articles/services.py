from django.utils import timezone
from django.db.models import Count, Q
from datetime import datetime, timedelta
from .models import Article

class ArticleService:
    
    @staticmethod
    def create_article(data):
        """Create a new article"""
        article_data = data.copy()
        
        # Set submitted_at if status is pending_review (default)
        if article_data.get('status') == 'pending_review':
            article_data['submitted_at'] = timezone.now()
        
        # Set published_at if status is published
        if article_data.get('status') == 'published':
            article_data['published_at'] = timezone.now()
            
        article = Article.objects.create(**article_data)
        return article
    
    @staticmethod
    def update_article(article_id, data):
        """Update an existing article"""
        try:
            article = Article.objects.get(id=article_id)
            
            # Handle status transitions
            if 'status' in data:
                new_status = data['status']
                
                if new_status == 'pending_review' and article.status != 'pending_review':
                    data['submitted_at'] = timezone.now()
                
                if new_status == 'published' and article.status != 'published':
                    data['published_at'] = timezone.now()
                    
                if new_status == 'rejected' and article.status != 'rejected':
                    data['rejected_at'] = timezone.now()
            
            for field, value in data.items():
                setattr(article, field, value)
            
            article.save()
            return article
            
        except Article.DoesNotExist:
            return None
    
    @staticmethod
    def approve_article(article_id, approved_by, approved_by_name, notes=None):
        """Approve an article"""
        try:
            article = Article.objects.get(id=article_id)
            
            article.status = 'published'
            article.approved_by = approved_by
            article.approved_by_name = approved_by_name
            article.published_at = timezone.now()
            article.save()
            
            return article
            
        except Article.DoesNotExist:
            return None
    
    @staticmethod
    def reject_article(article_id, rejected_by, rejected_by_name, rejection_reason):
        """Reject an article"""
        try:
            article = Article.objects.get(id=article_id)
            
            article.status = 'rejected'
            article.rejected_by = rejected_by
            article.rejected_by_name = rejected_by_name
            article.rejection_reason = rejection_reason
            article.rejected_at = timezone.now()
            article.save()
            
            return article
            
        except Article.DoesNotExist:
            return None
    
    @staticmethod
    def get_articles(filters=None):
        """Get articles with filtering and pagination"""
        queryset = Article.objects.all()
        
        if filters:
            status = filters.get('status')
            author_id = filters.get('author_id')
            category = filters.get('category')
            business_id = filters.get('business_id', 'default_business')
            
            queryset = queryset.filter(business_id=business_id)
            
            if status:
                queryset = queryset.filter(status=status)
            if author_id:
                queryset = queryset.filter(author_id=author_id)
            if category:
                queryset = queryset.filter(category=category)
        
        return queryset
    
    @staticmethod
    def get_dashboard_stats(business_id='default_business'):
        """Get dashboard statistics"""
        today = timezone.now().date()
        
        # Basic counts
        total_articles = Article.objects.filter(business_id=business_id).count()
        pending_review = Article.objects.filter(
            business_id=business_id, 
            status='pending_review'
        ).count()
        published = Article.objects.filter(
            business_id=business_id, 
            status='published'
        ).count()
        rejected = Article.objects.filter(
            business_id=business_id, 
            status='rejected'
        ).count()
        
        # Today's submissions
        today_submissions = Article.objects.filter(
            business_id=business_id,
            submitted_at__date=today
        ).count()
        
        # Recent articles for review
        recent_articles = Article.objects.filter(
            business_id=business_id,
            status='pending_review'
        ).order_by('-submitted_at')[:5]
        
        return {
            'total_articles': total_articles,
            'pending_review': pending_review,
            'published': published,
            'rejected': rejected,
            'today_submissions': today_submissions,
            'recent_articles': recent_articles
        }