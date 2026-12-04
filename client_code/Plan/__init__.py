from ._anvil_designer import PlanTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Plan(PlanTemplate):
  def __init__(self, **properties):
    super().__init__(**properties)

  def enable_search_btn(self, **event_args):
    self.search_btn.enabled = bool(
      self.location_name.text.strip() and self.location_search.text.strip()
    )

  def search_for_location(self, **event_args):
    place_name = self.location_name.text.strip()
    if not place_name:
      return
    address = self.location_search.text.strip()
    if not address:
      return
    results = GoogleMap.geocode(address=address)
    if not results:
      alert("No matching location found. Try a more specific search.")
      return

    location = results[0].geometry.location
    self.map_1.center = location
    self.map_1.zoom = 12
    self.map_1.markers = [
      GoogleMap.Marker(position=location, label=place_name, title=place_name)
    ]

  @handle("Add_Location", "click")
  def Add_Location_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form("SupplyMap.Send")

  @handle("Reciever_Button", "click")
  def Reciever_Button_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form("SupplyMap.Reciever")
