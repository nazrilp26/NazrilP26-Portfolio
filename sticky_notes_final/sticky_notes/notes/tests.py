from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteTests(TestCase):

    def setUp(self):
        # Create a sample note
        self.note = Note.objects.create(title="Test Note",
                                        content="This is a test note.")

    # Test the note list view
    def test_note_list_view(self):
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.note.title)

    # Test the note detail view
    def test_note_create_view(self):
        response = self.client.post(reverse('note_create'), {
            'title': 'New Note',
            'content': 'Content for new note'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Note.objects.filter(title='New Note').exists())

    # Test the note update view
    def test_note_update_view(self):
        response = self.client.post(reverse('note_update',
                                            args=[self.note.id]), {
            'title': 'Updated Note',
            'content': 'Updated content'
        })
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, 'Updated Note')

    # Test the note delete view
    def test_note_delete_view(self):
        response = self.client.post(reverse('note_delete',
                                            args=[self.note.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(id=self.note.id).exists())
