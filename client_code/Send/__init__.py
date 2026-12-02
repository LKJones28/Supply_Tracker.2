from ._anvil_designer import SendTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server


class Send(SendTemplate):
  def __init__(self, **properties):
    super().__init__(**properties)

  def enable_search_btn(self, **event_args):
    self.search_btn.enabled = (
      self.location_name.text != "" and self.location_search.text != ""
    )

  def search_for_location(self, **event_args):
    results = GoogleMap.geocode(address=self.location_search.text)
    result = results[0].geometry.location
    print(result)

  @handle("send_button_2", "click")
  def send_button_2_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form("SupplyMap.Plan")
