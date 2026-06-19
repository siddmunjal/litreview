from django.conf import settings
from django.db import models


class UserFollows(models.Model):
    """Represents one user following another.

    `user` follows `followed_user`. This is used to build the home feed:
    a logged-in user sees reviews and books posted by everyone they follow.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='following',
    )
    followed_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='followed_by',
    )

    class Meta:
        # A user can only follow another user once.
        unique_together = ('user', 'followed_user')
        verbose_name = 'follow relationship'
        verbose_name_plural = 'follow relationships'

    def __str__(self):
        return f'{self.user} follows {self.followed_user}'
