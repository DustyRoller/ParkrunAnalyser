from pathlib import Path
from sqlite3 import connect
from unittest import TestCase
from unittest.mock import patch

from import_parkrun_data import Event, _parse_data, populate_db


class TestImportParkrunData(TestCase):
    def tearDown(self):
        Path("test.db").unlink(missing_ok=True)

    def test_parse_data_returns_expected_data(self):
        lat = 51.410992
        lon = -0.335791
        coordinates = [lon, lat]
        event_name = "Bushy Park"

        events_data = {"events": {"features": [{"geometry": {"coordinates": coordinates}, "properties": {"EventShortName": event_name}},]}}

        event_data: list[Event] = _parse_data(events_data)

        self.assertEqual(1, len(event_data))

        event = event_data[0]
        self.assertEqual(lat, event.lat)
        self.assertEqual(lon, event.lon)
        self.assertEqual(event_name, event.name)

    @patch('import_parkrun_data._request_data')
    def test_populate_db_raises_error_if_db_does_not_exist(self, _request_data_mock):
        lat = 51.410992
        lon = -0.335791
        coordinates = [lon, lat]
        event_name = "Bushy Park"

        events_data = {"events": {"features": [{"geometry": {"coordinates": coordinates}, "properties": {"EventShortName": event_name}},]}}

        _request_data_mock.return_value = events_data

        db = Path("test.db")

        with self.assertRaises(FileNotFoundError) as context:
            populate_db(db)

        self.assertEqual(f"Database does not exist: {db}", str(context.exception))

    @patch('import_parkrun_data._request_data')
    def test_populate_db_raises_error_if_event_table_does_not_exist(self, _request_data_mock):
        lat = 51.410992
        lon = -0.335791
        coordinates = [lon, lat]
        event_name = "Bushy Park"

        events_data = {"events": {"features": [{"geometry": {"coordinates": coordinates}, "properties": {"EventShortName": event_name}},]}}

        _request_data_mock.return_value = events_data

        db = Path("test.db")

        # Connect and close to create an empty database.
        connect(db).close()

        with self.assertRaises(RuntimeError) as context:
            populate_db(db)

        self.assertEqual("Table 'Events' does not exist", str(context.exception))