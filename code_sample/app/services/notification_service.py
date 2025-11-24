from utils.logger import log_info

def send_email(to: str, subject: str, body: str) -> None:
    log_info(f"Sending email to={to} subject={subject}")
