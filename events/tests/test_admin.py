from datetime import timedelta

from django.contrib import admin
from django.test import TestCase
from django.utils import timezone

from events.models import Event, PublicationStatus
from events.tests.factories import EventFactory, KeywordFactory
from helevents.tests.factories import UserFactory


class TestEventAdmin(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = UserFactory(username="testadmin", is_staff=True, is_superuser=True)

        cls.event = EventFactory(data_source__pk="system")
        cls.event_change_url = f"/admin/events/event/{cls.event.id}/change/"
        cls.event_add_url = "/admin/events/event/add/"

        cls.keyword = KeywordFactory(
            publisher=cls.event.publisher, data_source=cls.event.data_source
        )

    def _get_request_data(self, update_data=None):
        data = {
            "name_fi": "Test event",
            "publisher": self.event.publisher_id,
            "start_time_0": "2024-06-12",
            "start_time_1": "06:00:00",
            "end_time_0": "2024-06-12",
            "end_time_1": "14:00:00",
            "keywords": [self.keyword.id],
            "provider_fi": "Test provider",
            "event_status": Event.Status.SCHEDULED,
            "publication_status": PublicationStatus.PUBLIC,
            "maximum_attendee_capacity": 1000000,
            "minimum_attendee_capacity": 500000,
        }

        if update_data:
            data.update(update_data)

        return data

    def _time_data(self, start_time, end_time):
        """Build start_time / end_time form data from aware datetimes."""
        start_local = timezone.localtime(start_time)
        end_local = timezone.localtime(end_time)
        return {
            "start_time_0": start_local.strftime("%Y-%m-%d"),
            "start_time_1": start_local.strftime("%H:%M:%S"),
            "end_time_0": end_local.strftime("%Y-%m-%d"),
            "end_time_1": end_local.strftime("%H:%M:%S"),
        }

    def setUp(self):
        self.client.force_login(self.admin)

    def test_event_admin_is_registered(self):
        is_registered = admin.site.is_registered(Event)
        self.assertTrue(is_registered)

    def test_create_event_with_large_max_and_min_attendee_capacity(self):
        self.assertEqual(Event.objects.count(), 1)

        self.client.post(self.event_add_url, self._get_request_data())

        self.assertEqual(Event.objects.count(), 2)

        new_event = Event.objects.last()
        self.assertEqual(new_event.maximum_attendee_capacity, 1000000)
        self.assertEqual(new_event.minimum_attendee_capacity, 500000)

    def test_update_event_with_large_max_and_min_attendee_capacity(self):
        self.assertEqual(Event.objects.count(), 1)
        self.assertIsNone(self.event.minimum_attendee_capacity)
        self.assertIsNone(self.event.maximum_attendee_capacity)

        self.client.post(self.event_change_url, self._get_request_data())

        self.assertEqual(Event.objects.count(), 1)

        self.event.refresh_from_db()
        self.assertEqual(self.event.maximum_attendee_capacity, 1000000)
        self.assertEqual(self.event.minimum_attendee_capacity, 500000)

    def test_create_event_sets_has_time_flags(self):
        """A new event gets its flags derived from the submitted timestamps."""
        start_time = timezone.now()
        end_time = start_time + timedelta(hours=2)

        self.client.post(
            self.event_add_url,
            self._get_request_data(self._time_data(start_time, end_time)),
        )

        new_event = Event.objects.last()
        self.assertTrue(new_event.has_start_time)
        self.assertTrue(new_event.has_end_time)

    def test_create_event_without_times_clears_has_time_flags(self):
        """The model defaults both flags to True, so creation must clear them."""
        self.client.post(
            self.event_add_url,
            self._get_request_data({"start_time_0": "", "start_time_1": ""}),
        )

        new_event = Event.objects.last()
        self.assertIsNone(new_event.start_time)
        self.assertFalse(new_event.has_start_time)
        self.assertTrue(new_event.has_end_time)

    def test_updating_time_fields_sets_has_time_flags(self):
        """Supplying a time field updates its flag, clearing it clears the flag."""
        start_time = timezone.now()
        end_time = start_time + timedelta(hours=2)
        self.event.has_start_time = True
        self.event.has_end_time = True
        self.event.save(
            update_fields=["has_start_time", "has_end_time", "last_modified_time"]
        )

        # Set both times to exact values.
        self.client.post(
            self.event_change_url,
            self._get_request_data(self._time_data(start_time, end_time)),
        )
        self.event.refresh_from_db()
        self.assertTrue(self.event.has_start_time)
        self.assertTrue(self.event.has_end_time)

        # Clear the end time, the flag must follow.
        self.client.post(
            self.event_change_url,
            self._get_request_data(
                {
                    "end_time_0": "",
                    "end_time_1": "",
                }
            ),
        )
        self.event.refresh_from_db()
        self.assertIsNone(self.event.end_time)
        self.assertFalse(self.event.has_end_time)

        # Supply the end time again, the flag must be set back.
        self.client.post(
            self.event_change_url,
            self._get_request_data(self._time_data(start_time, end_time)),
        )
        self.event.refresh_from_db()
        self.assertTrue(self.event.has_end_time)

    def test_unrelated_edit_preserves_imported_time_flags(self):
        """Importers store fallback timestamps with the flags set to False.

        Those flags must survive unrelated edits, otherwise the API starts
        reporting the fallback timestamps as exact times.
        """
        start_time = timezone.now()
        end_time = start_time + timedelta(days=2)
        self.event.start_time = start_time
        self.event.end_time = end_time
        self.event.has_start_time = False
        self.event.has_end_time = False
        self.event.save(
            update_fields=[
                "start_time",
                "end_time",
                "has_start_time",
                "has_end_time",
                "last_modified_time",
            ]
        )

        # Change something that is not a time field: the submitted time data
        # repeats the stored timestamps, so only the description differs.
        self.client.post(
            self.event_change_url,
            self._get_request_data(
                self._time_data(start_time, end_time) | {"description_fi": "Updated"}
            ),
        )

        self.event.refresh_from_db()
        self.assertEqual(self.event.description_fi, "Updated")
        self.assertFalse(self.event.has_start_time)
        self.assertFalse(self.event.has_end_time)
