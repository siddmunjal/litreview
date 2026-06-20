from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from accounts.models import UserFollows
from reviews.models import Book, Review

DEMO_PASSWORD = 'litreview123'


class Command(BaseCommand):
    """Populate the database with demo users, books, reviews, and follow
    relationships. This is what generated reviews/fixtures/initial_data.json
    — kept here so the demo data can be regenerated or restored at any time
    with: python manage.py seed_demo_data
    """

    help = 'Create demo users, books, reviews, and follows for local testing.'

    def handle(self, *args, **options):
        users = {}
        for username, email in [
            ('alice', 'alice@example.com'),
            ('ben', 'ben@example.com'),
            ('camille', 'camille@example.com'),
        ]:
            user, _ = User.objects.get_or_create(username=username, defaults={'email': email})
            user.set_password(DEMO_PASSWORD)
            user.save()
            users[username] = user

        books_data = [
            ('Dune', 'Frank Herbert',
             'A desert planet, a noble family, and a prophecy centuries in the making.', 'alice'),
            ('The Left Hand of Darkness', 'Ursula K. Le Guin',
             'An envoy navigates a world without fixed gender on a planet locked in ice.', 'ben'),
            ('Borges: Collected Fictions', 'Jorge Luis Borges',
             'Labyrinths, libraries, and mirrors — short fictions that fold back on themselves.',
             'camille'),
            ('Invisible Cities', 'Italo Calvino',
             'Marco Polo describes fifty-five imaginary cities to Kublai Khan.', 'alice'),
        ]
        books = {}
        for title, author, desc, creator in books_data:
            book, _ = Book.objects.get_or_create(
                title=title,
                defaults={'author': author, 'description': desc, 'created_by': users[creator]},
            )
            books[title] = book

        reviews_data = [
            ('alice', 'Dune', 5, 'A masterpiece of world-building',
             'Herbert balances politics, ecology, and myth without ever losing the plot.'),
            ('ben', 'Dune', 4, 'Dense but rewarding',
             'Took me a while to get into the terminology, but it pays off.'),
            ('camille', 'The Left Hand of Darkness', 5, 'Still ahead of its time',
             "Le Guin's central conceit feels more relevant with every reread."),
            ('alice', 'The Left Hand of Darkness', 4, 'Slow start, strong finish',
             'The journey across the ice is where the book really earns its ending.'),
            ('ben', 'Borges: Collected Fictions', 5, 'Short stories that outlast long novels',
             'Every piece rewards a second reading.'),
        ]
        for username, title, rating, headline, body in reviews_data:
            Review.objects.get_or_create(
                user=users[username], book=books[title], headline=headline,
                defaults={'rating': rating, 'body': body},
            )

        follow_pairs = [
            ('alice', 'ben'), ('alice', 'camille'), ('ben', 'camille'), ('camille', 'alice'),
        ]
        for follower, followed in follow_pairs:
            UserFollows.objects.get_or_create(user=users[follower], followed_user=users[followed])

        self.stdout.write(self.style.SUCCESS(
            f'Seeded {len(users)} users, {len(books)} books, '
            f'{Review.objects.count()} reviews, {len(follow_pairs)} follows.'
        ))
        self.stdout.write(f'Demo password for alice/ben/camille: {DEMO_PASSWORD}')
