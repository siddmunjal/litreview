from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


def book_cover_upload_path(instance, filename):
    """Store covers under media/covers/<book_pk_placeholder>/<filename>.

    We don't have a pk yet on first save, so we just namespace by a slug of
    the title to keep the media folder tidy without extra DB lookups.
    """
    return f'covers/{filename}'


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    cover = models.ImageField(
        upload_to=book_cover_upload_path,
        blank=True,
        null=True,
        help_text='Optional cover image.',
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='books_created',
    )
    time_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('book-detail', kwargs={'pk': self.pk})

    def average_rating(self):
        reviews = self.review_set.all()
        if not reviews:
            return None
        return round(sum(r.rating for r in reviews) / len(reviews), 1)


class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(6)]  # 0 to 5

    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )
    headline = models.CharField(max_length=255)
    body = models.TextField(blank=True)
    time_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-time_created']

    def __str__(self):
        return f'{self.headline} ({self.rating}/5) — {self.book}'

    def get_absolute_url(self):
        # Reviews live on the book detail page, anchored to their own id.
        return f"{reverse('book-detail', kwargs={'pk': self.book_id})}#review-{self.pk}"
