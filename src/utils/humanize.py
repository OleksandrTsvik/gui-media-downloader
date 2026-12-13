_BYTE_SI_BASE = 1000.0
_BYTE_IEC_BASE = 1024.0

_BYTE_SI_UNIT_PREFIXES = ("", "k", "M", "G", "T")
_BYTE_IEC_UNIT_PREFIXES = ("", "Ki", "Mi", "Gi", "Ti")


def humanize_bytes(
    bytesize: float,
    default: str = "",
    *,
    unit_suffix: str = "B",
    use_si_units: bool = True,
) -> str:
    if bytesize is None:
        return default

    base = _BYTE_SI_BASE if use_si_units else _BYTE_IEC_BASE
    unit_prefixes = _BYTE_SI_UNIT_PREFIXES if use_si_units else _BYTE_IEC_UNIT_PREFIXES

    value = float(bytesize)

    for unit_prefix in unit_prefixes[:-1]:
        if abs(value) < base:
            return f"{value:.2f} {unit_prefix}{unit_suffix}"

        value /= base

    return f"{value:.2f} {unit_prefixes[-1]}{unit_suffix}"


def humanize_byte_rate(
    bytes_per_second: float,
    default: str = "",
    *,
    use_si_units: bool = False,
) -> str:
    return humanize_bytes(bytes_per_second, default, unit_suffix="B/s", use_si_units=use_si_units)
