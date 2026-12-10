import datetime

from django.utils import timezone
from django.utils.text import slugify

from bakerydemo.breads.models import BreadPage, BreadsIndexPage, BreadType, Country


def make_bread(title="Test bread", origin="Testland", bread_type="Test type", published=None, **fields):
    """빵 페이지 하나. 기본 발행 시각은 예제 빵(2019)보다 이르게 잡아 목록 뒤쪽(-first_published_at)에 온다."""
    index = BreadsIndexPage.objects.get()
    country, _ = Country.objects.get_or_create(title=origin)
    kind, _ = BreadType.objects.get_or_create(title=bread_type)
    published = published or timezone.make_aware(datetime.datetime(2018, 1, 1))
    page = BreadPage(title=title, slug=slugify(title) or "bread", origin=country, bread_type=kind,
                     introduction=fields.pop("introduction", f"About {title}"), first_published_at=published, **fields)
    index.add_child(instance=page)
    return page


def make_breads(count, prefix="Extra bread"):
    """빵 count개. 발행 시각이 서로 달라 정렬이 결정적이다(번호가 클수록 더 이르다)."""
    base = timezone.make_aware(datetime.datetime(2018, 12, 31))
    return [make_bread(f"{prefix} {i:02d}", published=base - datetime.timedelta(days=i)) for i in range(1, count + 1)]
