
import smtplib
import csv
import os
import time

from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# Load email credentials
From = "vinaysambana1@gmail.com"
app_password = "lcqt edia vsfo djbn"
msg = MIMEMultipart()

# Email details
Subject = "Python Email Automation - Bulk Mail"
attachment = "attachment.pdf"

success_count = 0
failed_count = 0

# Validate credentials
if not From or not app_password:
    raise ValueError("Email credentials missing")

# Read recipients from CSV
with open("recipients.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    # Connect to Gmail SMTP
    with smtplib.SMTP("smtp.gmail.com", 587) as server:

        server.starttls()
        server.login(From, app_password)

        for row in reader:

            name = row["Name"].strip()
            To = row["Email"].strip()

            try:

                if not To:
                    raise ValueError("Email address is empty")

                # Create email message
                msg = MIMEMultipart()

                msg["From"] = From
                msg["To"] = To
                msg["Subject"] = Subject

                # Personalized email body
                body = f"""Hello {name},

Welcome to Python Email Automation!

This email was automatically generated
using Python CSV and SMTP modules.

Thank you!
"""

                msg.attach(MIMEText(body, "plain"))

                # Attach PDF file
                if os.path.isfile(attachment):

                    with open(attachment, "rb") as file_data:

                        part = MIMEBase("application", "octet-stream")

                        part.set_payload(file_data.read())

                        encoders.encode_base64(part)

                        part.add_header(
                            "Content-Disposition",
                            f'attachment; filename="{attachment}"'
                        )

                        msg.attach(part)

                # Send email
                server.sendmail(From, [To], msg.as_string())

                print(f"SUCCESS: Email Sent: {name} - {To}")

                success_count += 1
                status = "Success"

            except Exception as error:

                print(f"FAILED: {To} - {error}")

                failed_count += 1
                status = f"Failed: {error}"

            # Save delivery report
            with open("email_report.csv", "a", newline="", encoding="utf-8") as report:

                writer = csv.writer(report)

                if report.tell() == 0:
                    writer.writerow(["Name", "Email", "Status"])

                writer.writerow([name, To, status])

            # Delay between emails
            time.sleep(2)

# Final report
print("\n========== BULK EMAIL REPORT ==========")

print("Successful Emails:", success_count)
print("Failed Emails:", failed_count)
print("Total Emails:", success_count + failed_count)

print("=======================================")
