---
name: india-product-localisation
description: Adapt product copy, formats, payments, addresses and flows for Indian users across languages, devices and connectivity conditions.
---

# India Product Localisation

## Workflow
1. Formats: dates DD MMM YYYY, Indian number grouping (1,00,000), ₹ with no forced decimals, +91 phone validation accepting spaces.
2. Payments: UPI first, then cards/netbanking; show total including GST/fees before payment; handle UPI app-switch return states.
3. Addresses: PIN code first with city/state autofill, landmark field, no forced state dropdown ordering issues.
4. Language: plain English source copy, avoid idioms; plan Hindi/Telugu/Tamil strings with room for 30% expansion; test mixed-script rendering.
5. Devices/connectivity: test on mid-range Android, 4G throttling, offline retry, small storage.

## Checklist
- Names: single-field full name option, no forced first/last split
- OTP flows with resend timer, autofill, and fallback channel
- Festival/holiday calendars and IST timezone handling explicit
- Support hours and languages stated honestly

## Output format
Findings by area (Formats, Payments, Address, Language, Devices) with severity and fix.

## Failure modes
- Translating strings without localising formats or flows
- Assuming flagship phones and unlimited data
- Showing prices without taxes until the last step
