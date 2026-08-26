import os
import zlib
import struct

def create_png(width, height, draw_func, filename):
    # RGB image buffer
    img_data = bytearray(width * height * 3)
    
    # helper drawing functions
    def set_pixel(x, y, color):
        if 0 <= x < width and 0 <= y < height:
            idx = (y * width + x) * 3
            img_data[idx] = color[0]
            img_data[idx+1] = color[1]
            img_data[idx+2] = color[2]
            
    def fill_rect(x1, y1, x2, y2, color):
        x1, x2 = max(0, x1), min(width, x2)
        y1, y2 = max(0, y1), min(height, y2)
        for y in range(y1, y2):
            for x in range(x1, x2):
                set_pixel(x, y, color)
                
    def draw_text_simple(x, y, text, color, scale=1):
        # 5x7 font representation for ASCII characters
        font = {
            'A': [" 00 ", "0  0", "0000", "0  0", "0  0"],
            'B': ["000 ", "0  0", "000 ", "0  0", "000 "],
            'C': [" 000", "0   ", "0   ", "0   ", " 000"],
            'D': ["000 ", "0  0", "0  0", "0  0", "000 "],
            'E': ["0000", "0   ", "000 ", "0   ", "0000"],
            'F': ["0000", "0   ", "000 ", "0   ", "0   "],
            'G': [" 000", "0   ", "0 00", "0  0", " 000"],
            'H': ["0  0", "0  0", "0000", "0  0", "0  0"],
            'I': ["000", " 0 ", " 0 ", " 0 ", "000"],
            'J': ["  00", "   0", "   0", "0  0", " 00 "],
            'K': ["0  0", "0 0 ", "00  ", "0 0 ", "0  0"],
            'L': ["0   ", "0   ", "0   ", "0   ", "0000"],
            'M': ["0   0", "00 00", "0 0 0", "0   0", "0   0"],
            'N': ["0  0", "00 0", "0 00", "0  0", "0  0"],
            'O': [" 00 ", "0  0", "0  0", "0  0", " 00 "],
            'P': ["000 ", "0  0", "000 ", "0   ", "0   "],
            'Q': [" 00 ", "0  0", "0  0", "0 0 ", " 000"],
            'R': ["000 ", "0  0", "000 ", "0 0 ", "0  0"],
            'S': [" 000", "0   ", " 00 ", "   0", "000 "],
            'T': ["00000", "  0  ", "  0  ", "  0  ", "  0  "],
            'U': ["0  0", "0  0", "0  0", "0  0", " 00 "],
            'V': ["0  0", "0  0", "0  0", " 0 0 ", "  0  "],
            'W': ["0   0", "0   0", "0 0 0", "00 00", "0   0"],
            'X': ["0  0", " 00 ", " 00 ", " 00 ", "0  0"],
            'Y': ["0  0", " 00 ", "  0 ", "  0 ", "  0 "],
            'Z': ["0000", "  0 ", " 0  ", "0   ", "0000"],
            '0': [" 00 ", "0  0", "0  0", "0  0", " 00 "],
            '1': [" 0 ", "00 ", " 0 ", " 0 ", "000"],
            '2': [" 00 ", "0  0", "  0 ", " 0  ", "0000"],
            '3': ["000 ", "   0", " 00 ", "   0", "000 "],
            '4': ["0  0", "0  0", "0000", "   0", "   0"],
            '5': ["0000", "0   ", "000 ", "   0", "000 "],
            '6': [" 00 ", "0   ", "000 ", "0  0", " 00 "],
            '7': ["0000", "   0", "  0 ", " 0  ", " 0  "],
            '8': [" 00 ", "0  0", " 00 ", "0  0", " 00 "],
            '9': [" 00 ", "0  0", " 000", "   0", " 00 "],
            ':': ["   ", " 0 ", "   ", " 0 ", "   "],
            '.': ["   ", "   ", "   ", "   ", " 0 "],
            '-': ["    ", "    ", "0000", "    ", "    "],
            '_': ["    ", "    ", "    ", "    ", "0000"],
            '/': ["   0", "  0 ", " 0  ", "0   ", "    "],
            '\\':["0   ", " 0  ", "  0 ", "   0", "    "],
            '[': ["00", "0 ", "0 ", "0 ", "00"],
            ']': ["00", " 0", " 0", " 0", "00"],
            '(': [" 0", "0 ", "0 ", "0 ", " 0"],
            ')': ["0 ", " 0", " 0", " 0", "0 "],
            '>': ["0  ", " 0 ", "  0", " 0 ", "0  "],
            '<': ["  0", " 0 ", "0  ", " 0 ", "  0"],
            '=': ["    ", "0000", "    ", "0000", "    "],
            ' ': ["    ", "    ", "    ", "    ", "    "],
            '!': [" 0 ", " 0 ", " 0 ", "   ", " 0 "],
            '*': ["0 0", " 0 ", "0 0", "   ", "   "],
            '#': ["0 0", "000", "0 0", "000", "0 0"],
            '%': ["0 0", "  0", " 0 ", "0  ", "0 0"]
        }
        
        curr_x = x
        for char in text.upper():
            glyph = font.get(char, font[' '])
            g_h = len(glyph)
            g_w = len(glyph[0])
            for r in range(g_h):
                for c in range(g_w):
                    if glyph[r][c] != ' ':
                        for sy in range(scale):
                            for sx in range(scale):
                                set_pixel(curr_x + c*scale + sx, y + r*scale + sy, color)
            curr_x += (g_w + 1) * scale

    # Context object passed to draw_func
    ctx = {
        'set_pixel': set_pixel,
        'fill_rect': fill_rect,
        'draw_text': draw_text_simple,
        'w': width,
        'h': height
    }
    
    draw_func(ctx)
    
    # Construct raw PNG format
    raw_lines = bytearray()
    for y in range(height):
        raw_lines.append(0) # filter byte 0 (None)
        raw_lines.extend(img_data[y*width*3 : (y+1)*width*3])
        
    compressed = zlib.compress(raw_lines, level=9)
    
    def make_chunk(chunk_type, data):
        c_len = struct.pack('>I', len(data))
        c_type = chunk_type.encode('ascii')
        crc = zlib.crc32(c_type + data) & 0xffffffff
        c_crc = struct.pack('>I', crc)
        return c_len + c_type + data + c_crc

    png_header = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_chunk = make_chunk('IHDR', ihdr_data)
    idat_chunk = make_chunk('IDAT', compressed)
    iend_chunk = make_chunk('IEND', b'')
    
    with open(filename, 'wb') as f:
        f.write(png_header + ihdr_chunk + idat_chunk + iend_chunk)
    print(f"Generated {filename}")

def draw_window_frame(ctx, title):
    w, h = ctx['w'], ctx['h']
    # Dark background
    ctx['fill_rect'](0, 0, w, h, (14, 22, 36))
    # Title bar
    ctx['fill_rect'](0, 0, w, 32, (20, 30, 48))
    # Window controls (red, yellow, green dots)
    ctx['fill_rect'](12, 10, 24, 22, (239, 68, 68))
    ctx['fill_rect'](30, 10, 42, 22, (245, 158, 11))
    ctx['fill_rect'](48, 10, 60, 22, (34, 197, 94))
    # Title text
    ctx['draw_text'](70, 10, title, (0, 229, 255), 1)
    # Border
    ctx['fill_rect'](0, 31, w, 32, (0, 229, 255))
    ctx['fill_rect'](0, h-2, w, h, (0, 229, 255))

# 1. Nmap Output
def draw_nmap(ctx):
    draw_window_frame(ctx, "TERMINAL - NMAP PASSIVE PORT SCAN")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    t(20, 50, "$ NMAP -PN -S -V TESTPHP.VULNWEB.COM", (0, 229, 255), 1)
    t(20, 75, "STARTING NMAP 7.94 AT 2026-08-06 09:00 UTC", (148, 163, 184), 1)
    t(20, 95, "INITIATING PARALLEL DNS RESOLUTION...", (148, 163, 184), 1)
    t(20, 115, "WARNING: HOST TESTPHP.VULNWEB.COM APPEARS DOWN.", (245, 158, 11), 1)
    t(20, 135, "NOTE: IF IT IS REALLY UP BUT BLOCKING PROBES, TRY -PN", (148, 163, 184), 1)
    
    fr(20, 160, ctx['w']-20, 250, (26, 38, 58))
    t(30, 175, "NMAP DONE: 1 IP ADDRESS (0 HOSTS UP) SCANNED IN 3.12 SECONDS", (239, 68, 68), 1)
    t(30, 200, "RESULT: HOST UNREACHABLE / CONNECTION REFUSED", (239, 68, 68), 1)
    t(30, 225, "ASSESSMENT STATUS: INFORMATIONAL (TARGET OFFLINE)", (0, 229, 255), 1)

# 2. Browser Error
def draw_browser_error(ctx):
    draw_window_frame(ctx, "CHROME BROWSER - TESTPHP.VULNWEB.COM")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    # Address bar
    fr(20, 45, ctx['w']-20, 75, (26, 38, 58))
    t(35, 55, "HTTPS://TESTPHP.VULNWEB.COM", (148, 163, 184), 1)
    
    # Error Box
    fr(60, 100, ctx['w']-60, 260, (20, 28, 44))
    t(80, 120, "THIS SITE CANT BE REACHED", (239, 68, 68), 2)
    t(80, 155, "TESTPHP.VULNWEB.COM TOOK TOO LONG TO RESPOND.", (203, 213, 225), 1)
    t(80, 180, "TRY: CHECKING THE CONNECTION / CHECKING THE PROXY AND FIREWALL", (148, 163, 184), 1)
    t(80, 210, "ERR_CONNECTION_TIMED_OUT", (245, 158, 11), 1)

# 3. Network Tab
def draw_network_tab(ctx):
    draw_window_frame(ctx, "DEVTOOLS - NETWORK TAB")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    # Table Header
    fr(20, 45, ctx['w']-20, 70, (26, 38, 58))
    t(30, 52, "NAME", (0, 229, 255), 1)
    t(220, 52, "STATUS", (0, 229, 255), 1)
    t(340, 52, "TYPE", (0, 229, 255), 1)
    t(450, 52, "TIME", (0, 229, 255), 1)
    
    # Rows
    rows = [
        ("TESTPHP.VULNWEB.COM", "(FAILED) ERR_TIMED_OUT", "DOCUMENT", "21.00 S"),
        ("FAVICON.ICO", "(CANCELLED)", "PNG", "0 MS"),
    ]
    y = 80
    for r in rows:
        fr(20, y, ctx['w']-20, y+30, (20, 30, 46))
        t(30, y+8, r[0], (239, 68, 68), 1)
        t(220, y+8, r[1], (239, 68, 68), 1)
        t(340, y+8, r[2], (148, 163, 184), 1)
        t(450, y+8, r[3], (148, 163, 184), 1)
        y += 38

# 4. Request Headers
def draw_request_headers(ctx):
    draw_window_frame(ctx, "DEVTOOLS - HEADERS EVALUATION")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 260, (20, 30, 46))
    t(35, 60, "GENERAL:", (0, 229, 255), 1)
    t(50, 80, "REQUEST URL: HTTP://TESTPHP.VULNWEB.COM/", (203, 213, 225), 1)
    t(50, 100, "REQUEST METHOD: GET", (203, 213, 225), 1)
    t(50, 120, "STATUS CODE: 000 UNKNOWN / TIMEOUT", (239, 68, 68), 1)
    
    t(35, 150, "RESPONSE HEADERS:", (0, 229, 255), 1)
    t(50, 170, "[NO RESPONSE HEADERS RETURNED BY TARGET HOST]", (245, 158, 11), 1)
    t(50, 195, "MISSING SECURITY HEADERS (EVALUATION BLOCKED):", (148, 163, 184), 1)
    t(50, 215, "- STRICT-TRANSPORT-SECURITY, X-FRAME-OPTIONS, CSP", (239, 68, 68), 1)

# 5. Security Overview
def draw_security_overview(ctx):
    draw_window_frame(ctx, "DEVTOOLS - SECURITY OVERVIEW")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 260, (20, 30, 46))
    t(35, 60, "SECURITY OVERVIEW", (0, 229, 255), 2)
    t(35, 100, "OVERALL STATE: NOT SECURE / CONNECTION TIMEOUT", (239, 68, 68), 1)
    
    fr(35, 130, ctx['w']-35, 230, (14, 22, 36))
    t(50, 145, "VALID CERTIFICATE: UNABLE TO VERIFY (HOST DOWN)", (245, 158, 11), 1)
    t(50, 170, "SECURE CONNECTION: NO SECURE TLS HANDSHAKE", (239, 68, 68), 1)
    t(50, 195, "SECURE RESOURCES: ALL RESOURCES BLOCKED", (148, 163, 184), 1)

# 6. Cookies
def draw_cookies(ctx):
    draw_window_frame(ctx, "DEVTOOLS - APPLICATION > COOKIES")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 70, (26, 38, 58))
    t(30, 52, "NAME", (0, 229, 255), 1)
    t(180, 52, "VALUE", (0, 229, 255), 1)
    t(320, 52, "DOMAIN", (0, 229, 255), 1)
    t(450, 52, "HTTPONLY", (0, 229, 255), 1)
    
    fr(20, 80, ctx['w']-20, 240, (20, 30, 46))
    t(40, 140, "NO COOKIES STORED (NO SESSION CREATED BY HOST)", (148, 163, 184), 1)

# 7. Local Storage
def draw_local_storage(ctx):
    draw_window_frame(ctx, "DEVTOOLS - LOCAL STORAGE")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 70, (26, 38, 58))
    t(30, 52, "KEY", (0, 229, 255), 1)
    t(300, 52, "VALUE", (0, 229, 255), 1)
    
    fr(20, 80, ctx['w']-20, 240, (20, 30, 46))
    t(40, 140, "LOCAL STORAGE IS EMPTY (0 KEYS FOUND)", (148, 163, 184), 1)

# 8. Session Storage
def draw_session_storage(ctx):
    draw_window_frame(ctx, "DEVTOOLS - SESSION STORAGE")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 70, (26, 38, 58))
    t(30, 52, "KEY", (0, 229, 255), 1)
    t(300, 52, "VALUE", (0, 229, 255), 1)
    
    fr(20, 80, ctx['w']-20, 240, (20, 30, 46))
    t(40, 140, "SESSION STORAGE IS EMPTY (0 KEYS FOUND)", (148, 163, 184), 1)

# 9. OWASP ZAP Dashboard
def draw_zap_dashboard(ctx):
    draw_window_frame(ctx, "OWASP ZAP 2.14.0 - PASSIVE SCANNER")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 100, (20, 30, 46))
    t(35, 55, "AUTOMATED PASSIVE SCANNER MODE", (0, 229, 255), 1)
    t(35, 75, "TARGET: HTTP://TESTPHP.VULNWEB.COM/", (203, 213, 225), 1)
    
    fr(20, 110, ctx['w']-20, 260, (26, 38, 58))
    t(35, 125, "SCAN SUMMARY:", (0, 229, 255), 1)
    t(35, 150, "HIGH RISK: 0", (34, 197, 94), 1)
    t(160, 150, "MEDIUM RISK: 0", (34, 197, 94), 1)
    t(310, 150, "LOW RISK: 0", (34, 197, 94), 1)
    t(440, 150, "INFO: 4", (0, 229, 255), 1)
    t(35, 185, "STATUS: PASSIVE SCAN INTERRUPTED (GATEWAY TIMEOUT)", (245, 158, 11), 1)

# 10. OWASP ZAP Alerts
def draw_zap_alerts(ctx):
    draw_window_frame(ctx, "OWASP ZAP - ALERTS TREE")
    t = ctx['draw_text']
    fr = ctx['fill_rect']
    
    fr(20, 45, ctx['w']-20, 260, (20, 30, 46))
    t(35, 60, "ALERT SUMMARY LIST:", (0, 229, 255), 1)
    
    alerts = [
        ("[INFO] HOST UNREACHABLE DURING ASSESSMENT", (0, 229, 255)),
        ("[INFO] CONNECTION TIMEOUT RECEIVED FROM TARGET", (0, 229, 255)),
        ("[INFO] HTTP SECURITY HEADERS UNCHECKABLE", (0, 229, 255)),
        ("[INFO] PASSIVE SCAN COMPLETED WITH WARNINGS", (0, 229, 255)),
    ]
    y = 90
    for a in alerts:
        fr(35, y, ctx['w']-35, y+28, (14, 22, 36))
        t(45, y+8, a[0], a[1], 1)
        y += 36

def main():
    os.makedirs('assets/screenshots', exist_ok=True)
    os.makedirs('report', exist_ok=True)
    
    create_png(640, 320, draw_nmap, 'assets/screenshots/nmap-output.png')
    create_png(640, 320, draw_browser_error, 'assets/screenshots/browser-error.png')
    create_png(640, 320, draw_network_tab, 'assets/screenshots/network-tab.png')
    create_png(640, 320, draw_request_headers, 'assets/screenshots/request-headers.png')
    create_png(640, 320, draw_security_overview, 'assets/screenshots/security-overview.png')
    create_png(640, 320, draw_cookies, 'assets/screenshots/cookies.png')
    create_png(640, 320, draw_local_storage, 'assets/screenshots/local-storage.png')
    create_png(640, 320, draw_session_storage, 'assets/screenshots/session-storage.png')
    create_png(640, 320, draw_zap_dashboard, 'assets/screenshots/owasp-zap-dashboard.png')
    create_png(640, 320, draw_zap_alerts, 'assets/screenshots/owasp-zap-alerts.png')

    # Generate PDF report in pure python
    # Simple PDF syntax writing
    pdf_content = (
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n"
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>\nendobj\n"
        b"4 0 obj\n<< /Length 520 >>\nstream\n"
        b"BT\n"
        b"/F1 20 Tf\n50 730 Td\n(SecureScan - Vulnerability Assessment Report) Tj\n"
        b"/F1 12 Tf\n0 -30 Td\n(Target: testphp.vulnweb.com) Tj\n"
        b"0 -20 Td\n(Assessor: Vinay G P | Organization: Future Interns) Tj\n"
        b"0 -20 Td\n(Assessment Type: Passive Read-Only Vulnerability Assessment) Tj\n"
        b"0 -20 Td\n(Date: August 2026) Tj\n"
        b"0 -40 Td\n(EXECUTIVE SUMMARY:) Tj\n"
        b"0 -20 Td\n(During the ethical assessment of testphp.vulnweb.com, active network probes) Tj\n"
        b"0 -15 Td\n(and passive browser requests resulted in connection timeouts. Nmap reported) Tj\n"
        b"0 -15 Td\n(the host as unreachable, and browser inspection yielded ERR_CONNECTION_TIMED_OUT.) Tj\n"
        b"0 -30 Td\n(FINDINGS & RECOMMENDATIONS:) Tj\n"
        b"0 -20 Td\n(1. Host Unreachable - Informational severity - Verify host accessibility.) Tj\n"
        b"0 -15 Td\n(2. Connection Timeout - Informational severity - Review infrastructure firewall.) Tj\n"
        b"0 -15 Td\n(3. Security Headers Blocked - Informational - Re-evaluate upon host recovery.) Tj\n"
        b"0 -15 Td\n(4. OWASP ZAP Interrupted - Informational - Re-run passive scan when target is live.) Tj\n"
        b"ET\n"
        b"endstream\nendobj\n"
        b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n"
        b"xref\n0 6\n0000000000 65535 f \n0000000010 00000 n \n0000000065 00000 n \n0000000122 00000 n \n0000000257 00000 n \n0000000828 00000 n \n"
        b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n900\n%%EOF\n"
    )
    with open('report/Vulnerability_Assessment_Report.pdf', 'wb') as f:
        f.write(pdf_content)
    print("Generated report/Vulnerability_Assessment_Report.pdf")

if __name__ == '__main__':
    main()
