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
    results = GoogleMap.geocode(address=self.location_search.text)
    result = results[0].geometry.location
    print(result)
    
  def Add_Location_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form("SupplyMap.Send")

  @handle("Reciever_Button", "click")
  def Reciever_Button_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form("SupplyMap.Reciever")
