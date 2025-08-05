import pandas as pd
import pdfkit

# Configure the path to wkhtmltopdf.exe manually
config = pdfkit.configuration(wkhtmltopdf=r'D:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe')

# Function to create HTML string for invoice
def create_html(data, index):
    invoice_number = data['วันที่'].replace('/', '')
    vat = data['รับโอน'] / 1.07
    vatt = data['รับโอน']-vat
    sum = data['รับโอน'] - vatt
    html_template = f"""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ใบกำกับภาษี {index}</title>
        <style>
            body {{
                font-family: 'Arial', sans-serif;
                padding: 20px;
                background-color: #fff;
            }}
            .invoice-box {{
                max-width: 800px;
                margin: auto;
                padding: 30px;
                border: 1px solid #eee;
                box-shadow: 0 0 10px rgba(0, 0, 0, 0.15);
                background-color: #fff;
            }}
            .title {{
                text-align: center;
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }}
            .header-section, .customer-section, .item-section {{
                margin-bottom: 20px;
            }}
            .header-section div, .customer-section div {{
                margin-bottom: 5px;
            }}
            .right {{
                text-align: right;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 20px;
            }}
            table, th, td {{
                border: 1px solid #000;
            }}
            th, td {{
                padding: 10px;
                text-align: left;
            }}
            .no-border {{
                border: none;
            }}
        </style>
    </head>
    <body>
        <div class="">
            <div class="title">ใบเสร็จรับเงิน/ใบกำกับภาษีอย่างย่อ</div>
            <div class="header-section">
                <div><strong>บริษัท เอสพีซี เติมเกมส์ออนไลน์ จำกัด (สำนักงานใหญ่)</strong></div>
                <div>เลขที่ 39/108 หมู่ที่ 11 ถนน มิตรไมตรี แขวง หนองจอก เขต หนองจอก</div>
                <div>กรุงเทพมหานคร 10530</div>
                <div>โทร. 093-903-7599 อีเมล์ spctopuponline@gmail.com</div>
                <div>เลขประจำตัวผู้เสียภาษี 0105567093470</div>
            </div>

            <div class="customer-section">
                <div class="right"><strong>เลขที่:</strong> 00{index}</div>
                <div class="right"><strong>วันที่:</strong> {data['วันที่']}</div>
            </div>

            <table>
                <tr>
                    <th>ลำดับ</th>
                    <th>รายการ</th>
                    <th>จำนวน</th>
                    <th>ราคาต่อหน่วย</th>
                    <th>จำนวนเงิน</th>
                </tr>
                <tr>
                    <td>1</td>
                    <td>เติมเกมส์มือถือออนไลน์</td>
                    <td>1</td>
                    <td>{float(sum):,.2f}</td>
                    <td>{float(sum):,.2f}</td>
                </tr>
                <tr>
                    <td colspan="4" class="right"><strong>ราคารวมทั้งสิ้น</strong></td>
                    <td>{float(sum):,.2f}</td>
                </tr>
                <tr>
                    <td colspan="4" class="right">จำนวนภาษีมูลค่าเพิ่ม 7%</td>
                    <td>{vatt:,.2f}</td>
                </tr>
                <tr>
                    <td colspan="4" class="right"><strong>จำนวนเงินรวมทั้งสิ้น</strong></td>
                    <td>{float(data['รับโอน']):,.2f}</td>
                </tr>
            </table>

            <div class="footer-section">
                <div style="display: flex; justify-content: space-between;">
                    
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    #<div>ลงชื่อ นาย ปฏิภาณ แต้มกระโทก ผู้รับ</div>
    return html_template

# Read CSV file using pandas
df = pd.read_csv('รับ_sorted_file.csv')

options = {
    'no-outline': None,  # ปิดการแสดงกรอบของไฟล์ PDF
    'disable-smart-shrinking': None,  # ปิดการย่อขนาดอัตโนมัติของ PDF
    'no-print-media-type': None  # ปิดการแสดงผลสำหรับการพิมพ์
}

# Loop through each row in the DataFrame and create PDF for each invoice
for index, row in df.iterrows():
    # Generate HTML content
    html_content = create_html(row, index + 1)
    
    # Save as PDF
    pdf_filename = f"invoice_7_2025/invoice_{index + 1}.pdf"
    pdfkit.from_string(html_content, pdf_filename, configuration=config, options=options)
    print(f"PDF created: {pdf_filename}")
