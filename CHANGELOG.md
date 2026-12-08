# Changelog

## Unreleased

- Climate: set temperatures through the `_attr_native_*` attributes on Home Assistant 2026.11+ (old names are deprecated and stop working in 2027.11); older releases keep using the old names. Fixes #129.
- Add temperature offset calibration as a Number entity per supporting device, plus a `cielo_home.set_temperature_offset` service on climate entities. Per-call magnitude is capped at 8 by the protocol, so reaching the extremes of the ±15 range may require multiple calls.

## 1.0.0

- First version support for Cielo Home