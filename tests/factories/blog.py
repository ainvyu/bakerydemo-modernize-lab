import datetime

from django.utils.text import slugify

from bakerydemo.blog.models import BlogIndexPage, BlogPage


def make_blog_post(title="Test post", date_published=None, introduction="", **fields):
    index = BlogIndexPage.objects.get()
    page = BlogPage(title=title, slug=slugify(title) or "post", introduction=introduction or f"About {title}",
                    date_published=date_published or datetime.date(2018, 1, 1), **fields)
    index.add_child(instance=page)
    return page


def make_blog_posts(count, prefix="Zebracrumb"):
    """제목에 같은 낱말(prefix)이 들어간 글 count개(검색 쪽 경계 확인용)."""
    return [make_blog_post(f"{prefix} {i:02d}") for i in range(1, count + 1)]
