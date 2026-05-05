
class SendEmailAction:
    def execute(self, payload):
        return {"status": "email_sent", "payload": payload}

class WebhookAction:
    def execute(self, payload):
        return {"status": "webhook_called", "payload": payload}

class ExtractDataAction:
    def execute(self, text):
        return {
            "vendor": "ABC Pvt Ltd",
            "amount": "75000",
            "due_date": "2026-05-30"
        }

class ApprovalGateAction:
    def execute(self, amount):
        return amount < 50000

class LogDatabaseAction:
    def execute(self, data):
        return {"status": "logged", "data": data}
