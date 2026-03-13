# Import the serializers module from Django REST framework for creating API serializers
from rest_framework import serializers
# Import the BlogPost model to serialize it
from .models import BlogPost

# Serializer class for the BlogPost model, converts model instances to JSON and vice versa
class BlogPostSerializers(serializers.ModelSerializer):
    # Meta class defines the configuration for the serializer
    class Meta:
        # Specify the model that this serializer is based on
        model = BlogPost
        # List of fields from the model to include in the serialization
        fields = ["id", "title", "content", "published_date"]
