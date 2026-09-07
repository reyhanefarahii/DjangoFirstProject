from django import template
from blog.models import Post,Category
register = template.Library()

@register.simple_tag(name="rfko")
def hello():
    posts = Post.objects.filter(status = 1)
    return posts

@register.filter
def snippet(value,arg=2):
    return value[:arg]+"..."

@register.inclusion_tag('blog/papularposts.html')
def papularposts():
    posts = Post.objects.filter(status=1).order_by('-published_date')[:3]
    return {'posts':posts}

@register.inclusion_tag('blog/postcategories.html')
def postcategories():
    posts = Post.objects.filter(status=1)
    categories = Category.objects.all()
    cat_dic = {}
    for name in categories:
        cat_dic[name]=posts.filter(category=name).count()
    return {'categories':cat_dic}

@register.inclusion_tag('latestpost.html')
def latestpost():
    posts = Post.objects.filter(status=1).order_by('-published_date')[:6]
    return {'posts': posts}