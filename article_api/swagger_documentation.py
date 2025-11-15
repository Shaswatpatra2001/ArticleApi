from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework.permissions import AllowAny

schema_view = get_schema_view(
    openapi.Info(
        title="Article API",
        default_version="v1",
        description="API documentation for Article Management System",
        contact=openapi.Contact(email="support@example.com"),
    ),
    public=True,
    permission_classes=(AllowAny,),
)

# Request body schemas for Swagger with EXACT examples
article_create_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    required=['title', 'content', 'author_name', 'author_id'],
    properties={
        'title': openapi.Schema(type=openapi.TYPE_STRING, example="Article Title"),
        'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Optional subtitle"),
        'content': openapi.Schema(type=openapi.TYPE_STRING, example="<p>HTML content</p>"),
        'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/image.jpg"),
        'category': openapi.Schema(
            type=openapi.TYPE_STRING, 
            enum=['Technology', 'Science', 'Business', 'Health', 'Education', 'Other'],
            example="Technology"
        ),
        'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
        'author_id': openapi.Schema(type=openapi.TYPE_STRING, example="user-123"),
        'status': openapi.Schema(
            type=openapi.TYPE_STRING, 
            enum=['draft', 'pending_review', 'published'],
            example="pending_review",
            description="Auto-set for student, can be 'published' for staff"
        ),
    },
    example={
        "title": "Article Title",
        "subtitle": "Optional subtitle",
        "content": "<p>HTML content</p>",
        "cover_image_url": "https://example.com/image.jpg",
        "category": "Technology",
        "author_name": "John Doe",
        "author_id": "user-123",
        "status": "pending_review"
    }
)

article_update_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'title': openapi.Schema(type=openapi.TYPE_STRING, example="Updated Title"),
        'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Updated subtitle"),
        'content': openapi.Schema(type=openapi.TYPE_STRING, example="<p>Updated HTML content</p>"),
        'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/new-image.jpg"),
        'category': openapi.Schema(type=openapi.TYPE_STRING, example="Science"),
        'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
        'status': openapi.Schema(
            type=openapi.TYPE_STRING, 
            enum=['draft', 'pending_review', 'published'],
            example="pending_review",
            description="or 'published' for staff"
        ),
    },
    example={
        "title": "Updated Title",
        "subtitle": "Updated subtitle",
        "content": "<p>Updated HTML content</p>",
        "cover_image_url": "https://example.com/new-image.jpg",
        "category": "Science",
        "author_name": "John Doe",
        "status": "pending_review"
    }
)

# Response schemas with EXACT examples
article_create_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
        'title': openapi.Schema(type=openapi.TYPE_STRING, example="Article Title"),
        'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Optional subtitle"),
        'content': openapi.Schema(type=openapi.TYPE_STRING, example="<p>HTML content</p>"),
        'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/image.jpg"),
        'category': openapi.Schema(type=openapi.TYPE_STRING, example="Technology"),
        'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
        'author_id': openapi.Schema(type=openapi.TYPE_STRING, example="user-123"),
        'status': openapi.Schema(type=openapi.TYPE_STRING, example="pending_review"),
        'created_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
        'updated_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
    },
    example={
        "id": "art-abc123",
        "title": "Article Title",
        "subtitle": "Optional subtitle",
        "content": "<p>HTML content</p>",
        "cover_image_url": "https://example.com/image.jpg",
        "category": "Technology",
        "author_name": "John Doe",
        "author_id": "user-123",
        "status": "pending_review",
        "created_at": "2025-11-15T10:00:00Z",
        "updated_at": "2025-11-15T10:00:00Z"
    }
)

article_update_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
        'title': openapi.Schema(type=openapi.TYPE_STRING, example="Updated Title"),
        'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Updated subtitle"),
        'content': openapi.Schema(type=openapi.TYPE_STRING, example="<p>Updated HTML content</p>"),
        'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/new-image.jpg"),
        'category': openapi.Schema(type=openapi.TYPE_STRING, example="Science"),
        'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
        'author_id': openapi.Schema(type=openapi.TYPE_STRING, example="user-123"),
        'status': openapi.Schema(type=openapi.TYPE_STRING, example="pending_review"),
        'updated_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:05:00Z"),
    },
    example={
        "id": "art-abc123",
        "title": "Updated Title",
        "subtitle": "Updated subtitle",
        "content": "<p>Updated HTML content</p>",
        "cover_image_url": "https://example.com/new-image.jpg",
        "category": "Science",
        "author_name": "John Doe",
        "author_id": "user-123",
        "status": "pending_review",
        "updated_at": "2025-11-15T10:05:00Z"
    }
)

article_detail_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
        'title': openapi.Schema(type=openapi.TYPE_STRING, example="Article Title"),
        'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Optional subtitle"),
        'content': openapi.Schema(type=openapi.TYPE_STRING, example="<p>HTML content</p>"),
        'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/image.jpg"),
        'category': openapi.Schema(type=openapi.TYPE_STRING, example="Technology"),
        'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
        'author_id': openapi.Schema(type=openapi.TYPE_STRING, example="user-123"),
        'status': openapi.Schema(type=openapi.TYPE_STRING, example="pending_review"),
        'submitted_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
        'approved_by': openapi.Schema(type=openapi.TYPE_STRING, example="staff-456"),
        'approved_by_name': openapi.Schema(type=openapi.TYPE_STRING, example="Dr. Smith"),
        'rejection_reason': openapi.Schema(type=openapi.TYPE_STRING, example=None),
        'created_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
        'updated_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
    },
    example={
        "id": "art-abc123",
        "title": "Article Title",
        "subtitle": "Optional subtitle",
        "content": "<p>HTML content</p>",
        "cover_image_url": "https://example.com/image.jpg",
        "category": "Technology",
        "author_name": "John Doe",
        "author_id": "user-123",
        "status": "pending_review",
        "submitted_at": "2025-11-15T10:00:00Z",
        "approved_by": "staff-456",
        "approved_by_name": "Dr. Smith",
        "rejection_reason": None,
        "created_at": "2025-11-15T10:00:00Z",
        "updated_at": "2025-11-15T10:00:00Z"
    }
)

article_list_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'data': openapi.Schema(
            type=openapi.TYPE_ARRAY,
            items=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
                    'title': openapi.Schema(type=openapi.TYPE_STRING, example="Article Title"),
                    'subtitle': openapi.Schema(type=openapi.TYPE_STRING, example="Optional subtitle"),
                    'cover_image_url': openapi.Schema(type=openapi.TYPE_STRING, example="https://example.com/image.jpg"),
                    'category': openapi.Schema(type=openapi.TYPE_STRING, example="Technology"),
                    'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
                    'author_id': openapi.Schema(type=openapi.TYPE_STRING, example="user-123"),
                    'status': openapi.Schema(type=openapi.TYPE_STRING, example="pending_review"),
                    'submitted_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
                    'created_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
                }
            )
        ),
        'total': openapi.Schema(type=openapi.TYPE_INTEGER, example=25),
        'page': openapi.Schema(type=openapi.TYPE_INTEGER, example=1),
        'limit': openapi.Schema(type=openapi.TYPE_INTEGER, example=10),
    },
    example={
        "data": [
            {
                "id": "art-abc123",
                "title": "Article Title",
                "subtitle": "Optional subtitle",
                "cover_image_url": "https://example.com/image.jpg",
                "category": "Technology",
                "author_name": "John Doe",
                "author_id": "user-123",
                "status": "pending_review",
                "submitted_at": "2025-11-15T10:00:00Z",
                "created_at": "2025-11-15T10:00:00Z"
            }
        ],
        "total": 25,
        "page": 1,
        "limit": 10
    }
)

approve_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    required=['approved_by', 'approved_by_name'],
    properties={
        'approved_by': openapi.Schema(type=openapi.TYPE_STRING, example="staff-456"),
        'approved_by_name': openapi.Schema(type=openapi.TYPE_STRING, example="Dr. Smith"),
        'notes': openapi.Schema(type=openapi.TYPE_STRING, example="Good article, approved for publishing"),
    },
    example={
        "approved_by": "staff-456",
        "approved_by_name": "Dr. Smith",
        "notes": "Good article, approved for publishing"
    }
)

approve_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
        'status': openapi.Schema(type=openapi.TYPE_STRING, example="published"),
        'published_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T11:00:00Z"),
        'approved_by': openapi.Schema(type=openapi.TYPE_STRING, example="staff-456"),
        'approved_by_name': openapi.Schema(type=openapi.TYPE_STRING, example="Dr. Smith"),
        'updated_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T11:00:00Z"),
    },
    example={
        "id": "art-abc123",
        "status": "published",
        "published_at": "2025-11-15T11:00:00Z",
        "approved_by": "staff-456",
        "approved_by_name": "Dr. Smith",
        "updated_at": "2025-11-15T11:00:00Z"
    }
)

reject_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    required=['rejected_by', 'rejected_by_name', 'rejection_reason'],
    properties={
        'rejected_by': openapi.Schema(type=openapi.TYPE_STRING, example="staff-456"),
        'rejected_by_name': openapi.Schema(type=openapi.TYPE_STRING, example="Dr. Smith"),
        'rejection_reason': openapi.Schema(type=openapi.TYPE_STRING, example="Needs more citations and better formatting"),
    },
    example={
        "rejected_by": "staff-456",
        "rejected_by_name": "Dr. Smith",
        "rejection_reason": "Needs more citations and better formatting"
    }
)

reject_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
        'status': openapi.Schema(type=openapi.TYPE_STRING, example="rejected"),
        'rejection_reason': openapi.Schema(type=openapi.TYPE_STRING, example="Needs more citations and better formatting"),
        'rejected_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T11:05:00Z"),
        'rejected_by': openapi.Schema(type=openapi.TYPE_STRING, example="staff-456"),
        'rejected_by_name': openapi.Schema(type=openapi.TYPE_STRING, example="Dr. Smith"),
        'updated_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T11:05:00Z"),
    },
    example={
        "id": "art-abc123",
        "status": "rejected",
        "rejection_reason": "Needs more citations and better formatting",
        "rejected_at": "2025-11-15T11:05:00Z",
        "rejected_by": "staff-456",
        "rejected_by_name": "Dr. Smith",
        "updated_at": "2025-11-15T11:05:00Z"
    }
)

dashboard_stats_response = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'total_articles': openapi.Schema(type=openapi.TYPE_INTEGER, example=25),
        'pending_review': openapi.Schema(type=openapi.TYPE_INTEGER, example=3),
        'published': openapi.Schema(type=openapi.TYPE_INTEGER, example=20),
        'rejected': openapi.Schema(type=openapi.TYPE_INTEGER, example=2),
        'today_submissions': openapi.Schema(type=openapi.TYPE_INTEGER, example=1),
        'recent_articles': openapi.Schema(
            type=openapi.TYPE_ARRAY,
            items=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'id': openapi.Schema(type=openapi.TYPE_STRING, example="art-abc123"),
                    'title': openapi.Schema(type=openapi.TYPE_STRING, example="New Article"),
                    'author_name': openapi.Schema(type=openapi.TYPE_STRING, example="John Doe"),
                    'status': openapi.Schema(type=openapi.TYPE_STRING, example="pending_review"),
                    'submitted_at': openapi.Schema(type=openapi.TYPE_STRING, format='date-time', example="2025-11-15T10:00:00Z"),
                }
            )
        ),
    },
    example={
        "total_articles": 25,
        "pending_review": 3,
        "published": 20,
        "rejected": 2,
        "today_submissions": 1,
        "recent_articles": [
            {
                "id": "art-abc123",
                "title": "New Article",
                "author_name": "John Doe",
                "status": "pending_review",
                "submitted_at": "2025-11-15T10:00:00Z"
            }
        ]
    }
)