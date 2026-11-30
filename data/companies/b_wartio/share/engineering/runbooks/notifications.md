# Runbook: Alarm / notification mails not sent

Alert: `NotificationDeliveryFailing` (`wartio_notification_failures_total` rising).

1. Logs: `logcli query '{app="wartio-worker"} |= "notification.smtp"' --since=1h --output=jsonl`.
   `reason="auth"` → SMTP credentials are wrong (INC-2026-07: the provider rotated them and the secret was not
   updated). `reason="other"` → connectivity/relay problem.
2. Verify the SMTP secret matches the provider portal. Our relay is `smtp.postfuchs-mail.example`.
3. Test: send a test alarm from a staging tenant.

Mitigate: update the SMTP secret and `rollout restart` the workers. Alarms raised while mail was down are **not**
re-sent automatically — notify affected customers.
