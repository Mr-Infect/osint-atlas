# LAB-08-07 Instructor Solution

`notice_impersonation.eml` enters from `192.0.2.77` (`notice-alerts.test`); hop 1 (`10.99.99.5` @ 16:00Z > 14:05Z arrival) is a pre-boundary forged/skewed header, and neither SPF nor DKIM aligns with `org.example`. Conversely, `legitimate_forwarded.eml` breaks envelope SPF via forwarding (`partner-list.example.net`) while preserving aligned DKIM (`d=civic-partner.example`).
