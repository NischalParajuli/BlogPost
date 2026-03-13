from django.db import models

# Create your models here.

# Model representing a blog post in the database
class BlogPost(models.Model):
    # Title of the blog post, limited to 100 characters
    title = models.CharField(max_length=100)
    # Main content of the blog post, can be any length
    content = models.TextField()
    # Date and time when the post was published, automatically set when created
    published_date = models.DateTimeField(auto_now_add=True)

    # String representation of the model, returns the title
    def __str__(self):
        return self.title