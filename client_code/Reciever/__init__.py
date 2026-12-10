from ._anvil_designer import RecieverTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Reciever(RecieverTemplate):
  #Primary variables for most functions and showing information from the Send page
  def __init__(self, list=None, location_name=None, latitude=None, longitude=None, center_lat=None, center_lng=None, zoom=10, **properties):
    super().__init__(**properties)
    self.location_name = location_name
    self.latitude = latitude
    self.longitude = longitude

    if location_name:
      self.location_show.text = "Location Name: {}".format(location_name)

    if list:
      self.Supply_Recieve.text = "{}".format(list)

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

  #Denying the supplies
  @handle("Decline_Button", "click")
  def Decline_Supplies(self, **event_args):
    open_form("SupplyMap.Plan", declined=True)

  @handle("Accept_Button", "click")
  def Accept_Supplies(self, **event_args):
  def Accept_Button_click(self, **event_args):
    open_form("SupplyMap.Plan", accepted=True)
