from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from ..models import Note
from rest_framework.test import APITestCase

class NoteTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client.force_authenticate(user=self.user)
        
    def test_add_note(self):
        url = reverse('notes-list')
        print(f"URL for notes: {url}")
        data ={
            'title': "Test Note",
            'content': "This is a test note.",
            'completed': False
            
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)
        note = Note.objects.first()
        self.assertEqual(note.title, 'Test Note')
        self.assertEqual(note.content, 'This is a test note.')
        
        url = reverse('notes-detail', kwargs = {'pk': note.pk})
        data = {
            'title': "Updated Note",
            'content': "This is an updated note.",
            'completed': False
        }
        
        response = self.client.put(url,data, format='json')
        self.assertEqual(response.status_code, 200)
        note = Note.objects.first()
        self.assertEqual(note.title, 'Updated Note')
        self.assertEqual(note.content, 'This is an updated note.')