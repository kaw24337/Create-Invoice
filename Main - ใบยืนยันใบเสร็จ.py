import pandas as pd
import pdfkit

# Configure the path to wkhtmltopdf.exe manually
config = pdfkit.configuration(wkhtmltopdf=r'D:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe')

# Function to create HTML string for invoice
def create_html():
    html_template = f"""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ใบรับรองแทนใบเสร็จรับเงิน</title>
        <style>
            body {
                font-family: "TH Sarabun New", Arial, sans-serif;
                line-height: 1.6;
                margin: 20px;
            }
            h1, h2 {
                text-align: center;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
            }
            table, th, td {
                border: 1px solid black;
            }
            th, td {
                padding: 8px;
                text-align: center;
            }
            .signature {
                margin-top: 30px;
            }
            .signature div {
                margin-bottom: 20px;
            }
        </style>
    </head>
    <body>
        <h1>ใบรับรองแทนใบเสร็จรับเงิน</h1>
        <h2>บจ./หจก. ....................................................... (ผู้ซื้อ/ผู้รับบริการ)</h2>

        <table>
            <thead>
                <tr>
                    <th>วัน เดือน ปี</th>
                    <th>รายละเอียดรายจ่าย</th>
                    <th>จำนวนเงิน</th>
                    <th>หมายเหตุ</th>
                </tr>
            </thead>
            <tbody>
                <tr><td></td><td></td><td></td><td></td></tr>
                <tr><td></td><td></td><td></td><td></td></tr>
                <tr><td></td><td></td><td></td><td></td></tr>
                <tr><td></td><td></td><td></td><td></td></tr>
                <tr><td></td><td></td><td></td><td></td></tr>
                <tr><td></td><td></td><td></td><td></td></tr>
            </tbody>
        </table>

        <p>รวมทั้งสิ้น (ตัวอักษร) ......................................................</p>

        <p>
            ข้าพเจ้า .................................................................................................................
            ขอรับรองว่า รายจ่ายข้างต้นนี้ไม่อาจเรียกเก็บใบเสร็จรับเงินจากผู้รับได้
            และข้าพเจ้าได้จ่ายไปในงานของทางบริษัท/ห้างหุ้นส่วนจำกัด โดยแท้ ตั้งแต่วันที่ ...................... ถึงวันที่ ......................
        </p>

        <div class="signature">
            <div>ลงชื่อ ...................................................... (ผู้เบิกจ่าย)</div>
            <div>ลงชื่อ ...................................................... (ผู้อนุมัติ)</div>
        </div>
    </body>
    </html>
    """
    return html_template

html_content = create_html()
    
# Save as PDF
pdf_filename = f"test.pdf"
pdfkit.from_string(html_content, pdf_filename, configuration=config)
print(f"PDF created: {pdf_filename}")
