# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/libxrpl/protocol/STAmount.cpp:894-910 | `canonicalize` | canonicalize
- C02 | src/libxrpl/protocol/STAmount.cpp:896-910 | `integral()` | integral_branch
- C03 | src/libxrpl/protocol/STAmount.cpp:894-900 | `mOffset is in the range -96 to +80` | offset_range
- C04 | src/libxrpl/protocol/STAmount.cpp:894-900 | `10^15` | mantissa_range
- C05 | src/libxrpl/protocol/STAmount.cpp:1-100 | `STAmount` | stamount_impl
- C06 | src/libxrpl/protocol/STAmount.cpp:896-900 | `STAmount::canonicalize` | canonicalize_member

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
