
# Create your tests here.
from django.test import TestCase
from .models import Subject


class SubjectTest(TestCase):

    def test_subject_creation(self):

        subject = Subject.objects.create(
            name="Python"
        )

        self.assertEqual(
            subject.name,
            "Python"
        )