# Import render function from Django shortcuts (though not used here)
from django.shortcuts import render
# Import generics and status from Django REST framework for generic views and HTTP status codes
from rest_framework import generics, status
# Import Response class for returning API responses
from rest_framework.response import Response
# Import the BlogPost model
from .models import BlogPost
# Import the BlogPost serializer
from .serializers import BlogPostSerializers
# Import APIView for custom view classes
from rest_framework.views import APIView

# View for listing all blog posts and creating new ones
class BlogPostCreate(generics.ListCreateAPIView):
    # Queryset defines all BlogPost objects to work with
    queryset = BlogPost.objects.all()
    # Serializer class to use for converting model instances to JSON
    serializer_class = BlogPostSerializers

    # Custom delete method to delete all blog posts
    def delete(self, request, *args, **kwargs):
        BlogPost.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# This allows to acess individual posts in blogpost
# View for retrieving, updating, and deleting individual blog posts
class BlogPostRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    # Queryset defines all BlogPost objects to work with
    queryset = BlogPost.objects.all()
    # Serializer class to use for converting model instances to JSON
    serializer_class = BlogPostSerializers
    # Field to use for looking up individual objects (primary key)
    lookup_field = "pk"  # pk is primary key (id of blogpost)


# Custom view for listing blog posts with optional title filtering
class BlogPostList(APIView):
    # Handle GET requests to list blog posts
    def get(self, request, format=None):
        # Get the title query parameter from the request
        title = request.query_params.get("title", "")

        if title:
            # Filter blog posts by title (case-insensitive contains)
            blog_posts = BlogPost.objects.filter(title_icontains=title)
        else:
            # Get all blog posts if no title filter
            blog_posts = BlogPost.object.all()
        # Serialize the blog posts to JSON
        serializer = BlogPostSerializers(blog_posts, many=True)
        # Return the serialized data with HTTP 200 status
        return Response(serializer.data, status=status.HTTP_200_OK)
