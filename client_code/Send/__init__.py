from ._anvil_designer import SendTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Send(SendTemplate):
  def __init__(self, location_name=None, latitude=None, longitude=None, **properties):
    super().__init__(**properties)
    self.location_name = location_name
    self.latitude = latitude
    self.longitude = longitude

    if location_name:
      self.location_show.text = "Location Name: {}".format(location_name)

    if latitude is not None and longitude is not None:
      map_position = GoogleMap.LatLng(latitude, longitude)
      self.coordinates.text = "Coordinates: {}, {}".format(latitude, longitude)
      self.plan_map2.center = map_position
      self.plan_map2.zoom = 10
      self.plan_map2.add_component(
        GoogleMap.Marker(position=map_position, title=location_name or "Selected location")
      )

  @handle("Confirm_Button", "click")
  def Confirm_Button_click(self, **event_args):
    self.supply_list.visible = True
    self.Confirm_Button.visible = False
    self.Decline_Button.visible = False

  @handle("supply_list", "change")
  def supply_list_change(self, **event_args):
    self.send_button.enabled = bool(self.supply_list.text.strip())

  @handle("send_button_2", "click")
  def Return_Planner(self, **event_args):
    open_form("SupplyMap.Plan")
