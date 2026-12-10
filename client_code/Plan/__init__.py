from ._anvil_designer import PlanTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server

class Plan(PlanTemplate):
  #Primary variables for most functions
  def __init__(self, declined=False, accepted=False, **properties):
    super().__init__(**properties)
    self.declined_txt.visible = declined
    self.accepted_txt.visible = accepted
  def __init__(self, declined=False, accepted=False. **properties):
    super().__init__(**properties)
    self.declined_txt.visible = declined
    self.accepted_txt_txt.visible = accepted
    self.latitude = self.longitude = None
    self.location_marker = None

  #This is the function that enables the search button
  def enable_search_btn(self, **event_args):
    self.search_btn.enabled = bool(
      self.location_name.text.strip() and self.location_search.text.strip()
    )
    self.Add_Location.enabled = False
    self.latitude = self.longitude = None
    if self.location_marker is not None:
      self.location_marker.remove()
      self.location_marker = None

  #This is the function that finds the location's name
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

  #This is the event that goes to the next page and transfers the map's location to the sending page.
  @handle("Add_Location", "click")
  def Add_Location_click(self, **event_args):
    open_form("SupplyMap.Send", location_name=self.location_name.text.strip(), latitude=self.latitude, longitude=self.longitude)
