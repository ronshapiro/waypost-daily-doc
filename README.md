# waypost-daily-doc

Standalone custom action plugin for [`waypost`](https://github.com/ronshapiro/waypost) providing:

- **`daily_doc_message`** (alias `daily_doc_whatsapp`): reads a Google Doc at a scheduled time, sends its text to a WhatsApp group if non-empty, and clears the doc on success.
- **`daily_emoji_count_doc`**: counts unique group participants who reacted to or sent an emoji after today's prompt message and writes the count to a Google Doc. Supports an optional `time_range` (`"HH:MM-HH:MM"` or list of ranges) to ignore emoji reactions and messages outside those local-time ranges.

## Configuration in Waypost (`config.yaml`)

```yaml
plugins:
  - source: "git+https://github.com/ronshapiro/waypost-daily-doc.git"
    actions:
      - daily_doc_message
      - daily_emoji_count_doc
```

## Development

```bash
uv run ruff check
uv run ruff format --check
uv run pyright
uv run pytest
```
