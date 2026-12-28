from typing import Any
from unittest import TestCase

from import_parkrun_data import Event, _parse_data


class TestImportParkrunData(TestCase):
    def test_parse_data_returns_expected_data(self):
        lat = 51.410992
        lon = -0.335791
        coordinates = [lon, lat]
        event_name = "Bushy Park"

        events_data = {"events": { "features": [ { "geometry": { "coordinates": coordinates }, "properties": { "EventShortName": event_name } }, ] } }

        event_data: list[Event] = _parse_data(events_data)

        self.assertEqual(1, len(event_data))

        event = event_data[0]
        self.assertEqual(lat, event.lat)
        self.assertEqual(lon, event.lon)
        self.assertEqual(event_name, event.name)
