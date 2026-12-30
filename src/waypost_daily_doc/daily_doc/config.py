"""Config model of the `daily_doc_message` action."""

from datetime import time
from typing import Self

from waypost.api import ActionConfig, Defaults
from waypost.parsing import parse_clock_time


class DailyDocMessageConfig(ActionConfig):
  whatsapp_account: str = ""
  google_account: str = ""
  doc_id: str = ""
  schedule_time: str = ""

  def with_defaults(self, defaults: Defaults) -> Self:
    return self.model_copy(
      update={"google_account": self.google_account or defaults.google_account}
    )

  def get_schedule_time(self) -> time:
    """Parse `schedule_time` ("HH:MM"). Raises ValueError when missing or malformed."""
    return parse_clock_time(self.schedule_time, field_name="schedule_time")
