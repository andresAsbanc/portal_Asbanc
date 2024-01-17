from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Attachment, FileContent, FileName, FileType, Disposition
from django.conf import settings
import base64

class SendMail:

    def __init__(self, **kwargs):
        self.attachments = kwargs.get('attachments')
        self.subject = kwargs.get('subject')
        self.body = kwargs.get('body')
        self.from_email = kwargs.get('from_email')
        self.to = kwargs.get('to')

    def send_mail(self):
        message = Mail(
            from_email=self.from_email,
            to_emails=f'{self.to}',
            subject=self.subject,
            html_content=self.body)
        if self.attachments:
            with open(f'{settings.MEDIA_ROOT }/{self.attachments}', 'rb') as f:
                data = f.read()
                f.close()
            encoded_file = base64.b64encode(data).decode()

            attachedFile = Attachment(
                FileContent(encoded_file),
                FileName('attachment.pdf'),
                FileType('application/pdf'),
                Disposition('attachment')
            )
            message.attachment = attachedFile

        sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sg.send(message)
        print(response.status_code)
