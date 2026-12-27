"""Fits the boiler's own description (DAQPRJ) to the line the boiler really sends.

This module does not depend on Home Assistant.

Some firmware versions send values that their own description does not list. A Nano.4,
for example, describes 174 values and sends 177; the three extra ones are spread over
the line, so every value behind them moves. The number formats of the line show where
the extra values are: a channel declared with ``dop="0"`` never has a decimal point, one
with ``dop="2"`` always has two decimals, and temperatures are nearly always printed
with one. ``fit_daqprj`` looks for the places where the description fits best.

It is strict on purpose. The first part of the description, up to the outside temperature,
has to be the same as in a built-in layout and is never moved. If a value that becomes an entity could be in more than one
place, the description is rejected instead of guessed. Other channels whose place is not
certain become placeholders, which never turn into entities.
"""

from __future__ import annotations

from dataclasses import replace
from html import escape

from .layout import (
    AnalogChannel,
    Layout,
    LayoutError,
    builtin_layouts,
    count_decimals,
    extract_section,
    is_status_word,
    parse_custom_daqprj,
    parse_daqprj,
)
from .model import resolve_sensors

# More undescribed values than this mean that the description is from another firmware.
MAX_UNDESCRIBED = 8
# An alignment counts as possible if it is at most this much worse than the best one.
COST_MARGIN = 1
# The boiler's own values come first and end with this one, the average outside temperature.
# Values that a description lacks were only ever found behind it.
HEAD_END = "TA Gem."

_IMPOSSIBLE = 1_000_000


def fit_daqprj(text: str, values: tuple[str, ...] | list[str], *, title: str = "DAQPRJ") -> tuple[Layout, str]:
    """Return the layout for a line and the definition to store for it.

    The definition is ``text`` itself if it fits as it is. Otherwise it is a copy with
    placeholder channels where the boiler sends values it does not describe, so it can be
    parsed later without the line.
    """
    try:
        return parse_custom_daqprj(text, values, title=title), text
    except LayoutError as err:
        if err.reason != "count_mismatch":
            raise
        layout = parse_daqprj(text, key="custom", title=title)
        channels = _align(layout, values)
        if channels is None:
            raise
    definition = _write_definition(channels, text)
    fitted = parse_daqprj(definition, key="custom", title=title)
    if fitted.check(values):  # cannot happen; a wrong value would be worse than an error
        raise LayoutError("count_mismatch", "fitted definition does not match the line")
    return fitted, definition


def undescribed_values(original: str, definition: str) -> int:
    """Return how many values ``fit_daqprj`` added to a definition."""
    if original == definition:
        return 0
    count = [len(parse_daqprj(text, key="custom", title="").analog) for text in (original, definition)]
    return count[1] - count[0]


def _cost(channel: AnalogChannel, text: str) -> int:
    """Return how badly a value fits a channel (0 = well)."""
    decimals = count_decimals(text)
    if decimals is None:
        return _IMPOSSIBLE
    if channel.decimals is not None:
        return 0 if decimals == channel.decimals else _IMPOSSIBLE
    # Without a declaration the boiler prints one decimal, except for some whole numbers.
    return 0 if decimals == 1 else 1


def _extra_cost(text: str) -> int:
    """Return how unlikely it is that a value is one the boiler does not describe."""
    decimals = count_decimals(text)
    if decimals is None:
        return _IMPOSSIBLE
    # All known undescribed values are whole numbers.
    return 0 if decimals == 0 else 1


def _known_head(layout: Layout) -> int | None:
    """Return the length of the first part if a built-in layout starts the same way."""
    end = layout.find_analog(HEAD_END)
    if end is None:
        return None
    length = end.index + 1
    for known in builtin_layouts().values():
        known_end = known.find_analog(HEAD_END)
        if known_end is None or known_end.index != end.index:
            continue
        # Compared through find_analog, which copes with damaged umlauts.
        if all(layout.find_analog(channel.name) is layout.analog[channel.index] for channel in known.analog[:length]):
            return length
    return None


def _align(layout: Layout, values: tuple[str, ...] | list[str]) -> list[AnalogChannel | None] | None:
    """Assign the analog channels to the values, or return None if that is not certain.

    The result has one item per analog value; None stands for a value without a channel.
    """
    analog = layout.analog
    extra = len(values) - layout.value_count
    if not 0 < extra <= MAX_UNDESCRIBED:
        return None
    head = _known_head(layout)
    if head is None:
        return None
    # The status words are looked for at the very end of the line. That is only certain if
    # the last channel has declared decimals: it then cannot be mistaken for a status word.
    if not analog[-1].decimals or not all(map(is_status_word, values[len(values) - layout.digital_words :])):
        return None

    # best[i][j]: lowest cost of the first i channels with j undescribed values among them
    count = len(analog)
    before = [[_IMPOSSIBLE] * (extra + 1) for _ in range(count + 1)]
    for i in range(count + 1):
        for j in range(extra + 1):
            options = [0] if i == j == 0 else []
            if i:
                options.append(before[i - 1][j] + _cost(analog[i - 1], values[i - 1 + j]))
            if j and i >= head:
                options.append(before[i][j - 1] + _extra_cost(values[i + j - 1]))
            before[i][j] = min(options, default=_IMPOSSIBLE)
    # behind[i][j]: lowest cost of everything from there to the end
    behind = [[_IMPOSSIBLE] * (extra + 1) for _ in range(count + 1)]
    for i in range(count, -1, -1):
        for j in range(extra, -1, -1):
            options = [0] if i == count and j == extra else []
            if i < count:
                options.append(behind[i + 1][j] + _cost(analog[i], values[i + j]))
            if j < extra and i >= head:
                options.append(behind[i][j + 1] + _extra_cost(values[i + j]))
            behind[i][j] = min(options, default=_IMPOSSIBLE)

    limit = before[count][extra] + COST_MARGIN
    if limit >= _IMPOSSIBLE:
        return None

    needed = {item.channel.key for item in resolve_sensors(layout)}
    result: list[AnalogChannel | None] = [None] * (count + extra)
    for i, channel in enumerate(analog):
        places = [
            i + j
            for j in range(extra + 1)
            if before[i][j] + _cost(channel, values[i + j]) + behind[i + 1][j] <= limit
        ]
        if len(places) == 1:
            result[places[0]] = channel
        elif channel.key in needed:
            return None
    return result


def _write_definition(channels: list[AnalogChannel | None], text: str) -> str:
    """Write a DAQPRJ definition with placeholders for the values without a channel."""
    lines = ["<DAQPRJ>", "<ANALOG>"]
    for index, channel in enumerate(channels):
        # Layout treats names that start with "unused" as placeholders.
        channel = replace(channel, index=index) if channel else AnalogChannel(index, f"unused {index + 1}", "")
        unit = f' unit="{escape(channel.unit)}"' if channel.unit else ""
        decimals = f' dop="{channel.decimals}"' if channel.decimals is not None else ""
        lines.append(f'<CHANNEL id="{index}" name="{escape(channel.name)}"{unit}{decimals}/>')
    lines += ["</ANALOG>", f"<DIGITAL>{extract_section(text, 'DIGITAL') or ''}</DIGITAL>", "</DAQPRJ>"]
    return "\n".join(lines)
