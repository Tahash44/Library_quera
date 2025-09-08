import random
from django.core.management.base import BaseCommand
from faker import Faker
from books.models import Book, Author, Category, Library

fake = Faker()

class Command(BaseCommand):
    help = "Seed database with fake data"

    def handle(self, *args, **kwargs):
        # پاک کردن همه داده‌های قبلی
        Book.objects.all().delete()
        Author.objects.all().delete()
        Category.objects.all().delete()
        Library.objects.all().delete()

        self.stdout.write(self.style.WARNING("🔄 All old data deleted!"))

        # ساخت دسته‌بندی‌ها
        categories = []
        for _ in range(5):
            cat = Category.objects.create(name=fake.word().capitalize())
            categories.append(cat)

        # ساخت کتابخانه‌ها
        libraries = []
        for _ in range(3):
            lib = Library.objects.create(
                name=fake.company(),
                location=fake.city()
            )
            libraries.append(lib)

        # ساخت نویسنده‌ها
        authors = []
        for _ in range(20):
            author = Author.objects.create(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                country=fake.country(),
                birthday=fake.date_of_birth(minimum_age=25, maximum_age=80),
            )
            authors.append(author)

        # ساخت کتاب‌ها
        for _ in range(100):
            Book.objects.create(
                title=fake.sentence(nb_words=4),
                author=random.choice(authors),
                price=round(random.uniform(5, 100), 2),
                publish_date=fake.date_between(start_date="-10y", end_date="today"),
                category=random.choice(categories),
                description=fake.paragraph(nb_sentences=5),
                library=random.choice(libraries),
            )

        self.stdout.write(self.style.SUCCESS("✅ Successfully created 100 books!"))
