from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from blog.models import *
from django.utils import timezone
from django.core.paginator import Paginator,PageNotAnInteger,EmptyPage
from blog.forms import ContactForm,NewsletterForm,CommentForm
from django.contrib import messages
from taggit.models import Tag

# Create your views here.
def index_view(request):
    return render(request, "index.html")


def about_view(request):
    return render(request, "about.html")


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.name = 'ناشناس'
            contact.save()
            messages.add_message(request, messages.SUCCESS, 'add successfully')
        else:
            messages.add_message(request, messages.ERROR, 'did not successfully')
    form = ContactForm()
    return render(request, "contact.html",{'form':form})


def elements_view(request):
    return render(request, "elements.html")


def blog_home_view(request,**kwargs):
    posts = Post.objects.filter(status=1,published_date__lte=timezone.now())
    if kwargs.get('cat_name') != None:
        posts = posts.filter(category__name = kwargs['cat_name'])
    if kwargs.get('author_username') != None:
        posts = posts.filter(author__username = kwargs['author_username'])
    if kwargs.get('tag_name') != None:
        # posts = posts.filter(tags__name__in = kwargs['tag_name'])
        posts = posts.filter(tags__name=kwargs['tag_name'])

    posts = Paginator(posts,10)
    try: 
        page_number = request.GET.get('page')
        posts = posts.get_page(page_number)
    except PageNotAnInteger:
        posts = posts.get_page(1)
    except EmptyPage:
        posts = posts.get_page(1)
    context = {"posts": posts}
    return render(request, "blog/blog-home.html", context)


def blog_single_view(request, id):
        if request.method == 'POST':
            form = CommentForm(request.POST)
            print('*'*100)
            if form.is_valid():
                form.save()
                messages.add_message(request, messages.SUCCESS, 'add successfully')
            else:
                messages.add_message(request, messages.ERROR, 'did not successfully')
            print('*'*100)
        post = get_object_or_404(Post, id=id,status=1,published_date__lte=timezone.now())
        posts = Post.objects.filter(status=1,published_date__lte=timezone.now()).order_by("id")
        comments = Comment.objects.filter(post=post.id,approved=True)
        posts_list = list(posts)
        current_index = posts_list.index(post)
        prev_post = None
        next_post = None
        if current_index>0:
            prev_post = posts_list[current_index -1]
        if current_index < len(posts_list)-1:
            next_post = posts_list[current_index +1]
        post.counted_view += 1
        post.save()
        form = CommentForm()
        context = {"post": post, "prev_post":prev_post,"next_post":next_post,"comments":comments,"form":form}
        return render(request, "blog/blog-single.html", context)

def search_view(request):
    posts = Post.objects.filter(status=1)
    if request.method == "GET":
        if s:= request.GET.get('s'):
            posts = posts.filter(content__contains=s)
    context = {"posts":posts}
    return render(request,"blog/blog-home.html",context)

def newsletter_view(request):
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/')

def test(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("done")
        else:
            return HttpResponse("not valid")
    form = ContactForm()
    return render(request, "test.html",{'form':form})


def test1(request):
    # counted_view = Post()
    # counted_view.counted_view = counted_view +1
    # counted_view.save()

    return render(request, "test.html")