from ._anvil_designer import SendTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Send(SendTemplate):
  def __init__(
    #Default Map settings
    self, location_name=None, latitude=None, longitude=None,
    center_lat=None, center_lng=None, zoom=10, **properties
  ):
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
      self.plan_map2.center = map_center
      self.plan_map2.zoom = zoom
      self.plan_map2.add_component(
        GoogleMap.Marker(
          position=marker_position,
          title=location_name or "Selected location"
        )
      )

  @handle("Confirm_Button", "click")
  def Confirm_Button_click(self, **event_args):
    self.supply_list.visible = True
    self.label_4.visible = True
    self.exit_button.visible = True
    self.Confirm_Button.visible = False
    self.Decline_Button.visible = False

  @handle("supply_list", "change")
  def enable_send_btn(self, **event_args):
    self.send_button.enabled = bool(
      self.supply_list.text.strip()
    )
    self.send_button.enabled = False
    self.latitude = self.longitude = None
    if self.location_marker is not None:
      self.location_marker.remove()
      self.location_marker = None

  @handle("exit_button", "click")
  def exit_button_click(self, **event_args):
    center = self.plan_map2.center
    open_form("SupplyMap.Plan", location_name=self.location_name,
      latitude=self.latitude,
      longitude=self.longitude,
      center_lat=center.lat,
      center_lng=center.lng,
      zoom=self.plan_map2.zoom
    )

  @handle("send_button", "click")
  def send_button_click(self, **event_args):
    open_form("SupplyMap.Reciever", location_show=self.location_name.text.strip(), Supply_Recieve=self.supply_list.text.strip(), latitude=self.latitude, longitude=self.longitude)
