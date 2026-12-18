# LAB-08-07 Learning Objectives

1. Trace SMTP hops bottom-to-top and identify the exact external ingress MTA boundary.
2. Explain why `spf=pass` + `dkim=pass` for `notice-alerts.test` still yields `DMARC=fail` under `From: org.example`.
3. Diagnose mailing-list `spf=softfail` offsets rescued cleanly by aligned `DKIM` + `ARC`.
