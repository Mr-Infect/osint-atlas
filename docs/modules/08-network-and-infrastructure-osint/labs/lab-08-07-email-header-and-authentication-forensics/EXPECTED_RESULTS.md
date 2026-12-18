# LAB-08-07 Expected Results

`notice_impersonation.eml` flags `Hop 2` 6895s backward timestamp jump, `Reply-To` domain mismatch, unaligned `SPF`/`DKIM`, and `computed_dmarc_alignment_pass: false`. `legitimate_forwarded.eml` reports `computed_dmarc_alignment_pass: true`.
