"""Config model of the `daily_emoji_count_doc` action."""

from datetime import time
from typing import Self

from waypost.api import ActionConfig, Defaults
from waypost.parsing import extract_doc_id, parse_clock_time, parse_time_range


class DailyEmojiCountConfig(ActionConfig):
  whatsapp_account: str = ""
  google_account: str = ""
  doc_id: str = ""
  schedule_time: str | list[str] = ""
  time_range: str | list[str] = ""

  def with_defaults(self, defaults: Defaults) -> Self:
    return self.model_copy(
      update={"google_account": self.google_account or defaults.google_account}
    )

  def get_doc_id(self) -> str:
    return extract_doc_id(self.doc_id)

  def raw_schedule_times(self) -> list[str]:
    """Return the configured schedule time strings without parsing."""
    if isinstance(self.schedule_time, list):
      return list(self.schedule_time)
    text = self.schedule_time.strip()
    return [text] if text else []

  def get_schedule_times(self) -> list[time]:
    """Parse `schedule_time` ("HH:MM" or list). Raises ValueError when missing or malformed."""
    raw_entries = self.raw_schedule_times()
    if not raw_entries:
      raise ValueError("missing schedule_time")
    parsed = [parse_clock_time(entry, field_name="schedule_time") for entry in raw_entries]
    return list(dict.fromkeys(parsed))

  def get_schedule_time(self) -> time:
    """Return the first parsed schedule time."""
    return self.get_schedule_times()[0]

  def raw_time_ranges(self) -> list[str]:
    """Return the configured time range strings without parsing."""
    if isinstance(self.time_range, list):
      return list(self.time_range)
    text = self.time_range.strip()
    return [text] if text else []

  def get_time_ranges(self) -> list[tuple[time, time]]:
    """Parse `time_range` ("HH:MM-HH:MM" or list). Returns empty list when omitted."""
    raw_entries = self.raw_time_ranges()
    if not raw_entries:
      return []
    parsed = [parse_time_range(entry) for entry in raw_entries]
    return list(dict.fromkeys(parsed))
