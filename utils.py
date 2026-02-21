import qrcode
import io
import base64
from django.conf import settings

def generate_attendance_qr(data_string):
    """
    Generates a base64 encoded QR code for attendance marking.
    data_string usually contains student_id, subject_id, and a timestamp/token.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data_string)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return f"data:image/png;base64,{img_str}"
def send_mock_email(to_email, subject, message):
    """
    Mock email sender for demonstration.
    Logs email content to the console.
    """
    print(f"\n[MOCK EMAIL] To: {to_email}")
    print(f"[SUBJECT] {subject}")
    print(f"[MESSAGE] {message}\n")
    return True

def send_mock_sms(phone_number, message):
    """
    Mock SMS sender for demonstration.
    Logs SMS content to the console.
    """
    print(f"\n[MOCK SMS] To: {phone_number}")
    print(f"[MESSAGE] {message}\n")
    return True
