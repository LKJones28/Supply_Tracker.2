from ._anvil_designer import PlanTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server

class Plan(PlanTemplate):
  def __init__(
    #Default Map Settings
    self, location_name=None, latitude=None, longitude=None,
    center_lat=None, center_lng=None, zoom=10, **properties
  ):
    super().__init__(**properties)

    self.location_name.text = location_name or ""
    self.latitude = latitude
    self.longitude = longitude
    self.location_marker = None
    self.Add_Location.enabled = (
      latitude is not None and longitude is not None
    )

    if center_lat is not None and center_lng is not None:
      map_position = GoogleMap.LatLng(center_lat, center_lng)
    elif latitude is not None and longitude is not None:
      map_position = GoogleMap.LatLng(latitude, longitude)
    else:
      map_position = None

    if map_position is not None:
      self.plan_map.center = map_position
      self.plan_map.zoom = zoom

    if latitude is not None and longitude is not None:
      marker_position = GoogleMap.LatLng(latitude, longitude)
      self.location_marker = GoogleMap.Marker(
        position=marker_position,
        title=location_name or "Selected location"
      )
      self.plan_map.add_component(self.location_marker)

  def enable_search_btn(self, **event_args):
    self.search_btn.enabled = bool(
      self.location_name.text.strip() and self.location_search.text.strip()
    )
    self.Add_Location.enabled = False
    self.latitude = self.longitude = None
    if self.location_marker is not None:
      self.location_marker.remove()
      self.location_marker = None

  def search_for_location(self, **event_args):
    location = anvil.server.call("geocode_location", self.location_search.text)
    if location is None:
      alert("No matching location found. Check the address and try again.")
      return

    latitude = location["latitude"]
    longitude = location["longitude"]
    map_position = GoogleMap.LatLng(latitude, longitude)

    if self.location_marker is not None:
      self.location_marker.remove()

    self.location_marker = GoogleMap.Marker(
      position=map_position,
      title=self.location_name.text.strip()
    )
    self.plan_map.add_component(self.location_marker)
    self.plan_map.center = map_position
    self.plan_map.zoom = 10
    self.Add_Location.enabled = True
    self.latitude = latitude
    self.longitude = longitude

#events
  @handle("Add_Location", "click")
  def Add_Location_click(self, **event_args):
    center = self.plan_map.center
    open_form("SupplyMap.Send", location_name=self.location_name.text.strip(), latitude=self.latitude, longitude=self.longitude, center_lat=center.lat, center_lng=center.lng, zoom=self.plan_map.zoom)

  @handle("Reciever_Button", "click")
  def Reciever_Button_click(self, **event_args):
    open_form("SupplyMap.Reciever")
