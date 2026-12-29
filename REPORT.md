# Postfiatd STAmount Arithmetic Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: arithmetic, rounding, sign/zero normalization, native/IOU boundaries, synthetic model. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic decimal amount model (mantissa/offset canonicalization, zero sign), not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: STAmount::canonicalize normalizes mantissa/offset representation. Citation src/libxrpl/protocol/STAmount.cpp:894-910; harness case canonicalize.
- C02: Canonicalization branches on integral (native) amounts. Citation src/libxrpl/protocol/STAmount.cpp:896-910; harness case integral_branch.
- C03: mOffset range is -96 to +80 for IOU amounts. Citation src/libxrpl/protocol/STAmount.cpp:894-900; harness case offset_range.
- C04: Mantissa range documented 10^15 to 10^16-1. Citation src/libxrpl/protocol/STAmount.cpp:894-900; harness case mantissa_range.
- C05: STAmount implementation defines amount arithmetic. Citation src/libxrpl/protocol/STAmount.cpp:1-100; harness case stamount_impl.
- C06: Canonicalize is a member function returning void. Citation src/libxrpl/protocol/STAmount.cpp:896-900; harness case canonicalize_member.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
