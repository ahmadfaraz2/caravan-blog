import os
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt

from .models import Post
from .forms import PostForm   # we’ll create this form next


def post_list(request):
    """Display all posts in reverse‑chronological order."""
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "blog/post_list.html", {"posts": posts})

def post_detail(request, pk):
        """Show a single post with its rendered HTML content."""
        post = get_object_or_404(Post, pk=pk)
        return render(request, "blog/post_detail.html", {"post": post})


def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, "blog/post_form.html", {
        "form": form,
        "is_edit": True,               # flag used in the template
        "post": post,
    })


def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect("post_list")

    # GET → show a tiny confirmation page
    return render(request, "blog/post_confirm_delete.html", {"post": post})



def post_create(request):
    """Display a form with TinyMCE and handle its submission."""
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_success')
    else:
        form = PostForm()
    return render(request, "blog/post_form.html", {"form": form})


def post_success(request):
    return render(request, "blog/post_success.html")


# ------------------------------------------------------------------
# Image upload endpoint used by TinyMCE
# ------------------------------------------------------------------
@csrf_exempt
def upload_image(request):
    """Accept a file upload from TinyMCE and return its URL."""
    if request.method == "POST" and request.FILES.get("file"):
        image = request.FILES["file"]

        # ---- validation -------------------------------------------------
        if image.content_type not in ["image/jpeg", "image/png", "image/gif"]:
            return JsonResponse({"error": "Invalid file type"}, status=400)

        if image.size > 5 * 1024 * 1024:  # 5 MB limit
            return JsonResponse({"error": "File too large"}, status=400)

        # ---- save --------------------------------------------------------
        # Store under MEDIA_ROOT/tinymce/<original_name>
        upload_path = default_storage.save(
            os.path.join("tinymce", image.name), ContentFile(image.read())
        )
        image_url = settings.MEDIA_URL + upload_path

        return JsonResponse({"location": image_url})

    return JsonResponse({"error": "Invalid request"}, status=400)