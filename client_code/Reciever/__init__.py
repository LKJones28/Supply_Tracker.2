from ._anvil_designer import RecieverTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Reciever(RecieverTemplate):
  def __init__(self, location_name=None, latitude=None, longitude=None, center_lat=None, center_lng=None, zoom=10, **properties):
    super().__init__(**properties)
    self.location_name = location_name
    self.latitude = latitude
    self.longitude = longitude

    if location_name:
      self.location_show.text = "Location Name: {}".format(location_name)

    if latitude is not None and longitude is not None:
      self.coordinates.text = "Coordinates: {}, {}".format(
        latitude, longitude
      )

      if center_lat is not None and center_lng is not None:
        map_center = GoogleMap.LatLng(center_lat, center_lng)
      else:
        map_center = GoogleMap.LatLng(latitude, longitude)

      marker_position = GoogleMap.LatLng(latitude, longitude)
      self.map_recieve.center = map_center
      self.map_recieve.zoom = zoom
      self.map_recieve.add_component(
        GoogleMap.Marker(
          position=marker_position,
          title=location_name or "Selected location"
        )
      )
      
  def enable_search_btn(self, **event_args):
    self.search_btn.enabled = (
      self.location_name.text != "" and self.location_search.text != ""
    )

  def search_for_location(self, **event_args):
    results = GoogleMap.geocode(address=self.location_search.text)
    result = results[0].geometry.location
    print(result)

  @handle("button_1", "click")
  def button_1_click(self, **event_args):
    open_form("SupplyMap.Plan")

