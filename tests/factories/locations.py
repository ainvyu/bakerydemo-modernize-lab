from django.utils.text import slugify

from bakerydemo.locations.models import LocationPage, LocationsIndexPage


def make_location(title="Test location", address="1 Test Street", lat_long="64.1,-21.9", **fields):
    index = LocationsIndexPage.objects.get()
    page = LocationPage(title=title, slug=slugify(title) or "location", address=address, lat_long=lat_long, **fields)
    index.add_child(instance=page)
    return page
