# SecureScan – Website Vulnerability Assessment Portfolio

## 🛡️ Project Overview

**SecureScan** is a modern, high-tech, responsive cybersecurity portfolio website that presents a professional **Website Vulnerability Assessment** completed for the **Future Interns Cyber Security Internship**.

This platform is an ethical, read-only portfolio and reporting environment inspired by modern commercial cybersecurity dashboards (such as Microsoft Defender, CrowdStrike, Cloudflare, Tenable, and Nessus). It presents the assessment scope, methodology, observed findings, captured evidence, data analytics, and recommendations for target domain `testphp.vulnweb.com`.

---

## ✨ Features & Highlights

- 🌌 **Futuristic Cyber Security Theme**: Deep dark mode (`#08111F`) accented with Neon Cyan (`#00E5FF`) and Vibrant Blue (`#2962FF`).
- ⚡ **Interactive Background Grid & Particles**: Real-time HTML5 Canvas particle network animation with glowing cyber grid overlays.
- 📊 **Dynamic Dashboard Analytics**: 6 interactive Chart.js visualizations (Risk Severity Distribution, Stage Progress, Workflow Timeline, Completion Gauge, Results Breakdown, Tool Utilization).
- 🔍 **4 Detailed Vulnerability Findings**: Informational severity cards featuring host unreachability, connection timeouts, security header evaluations, and OWASP ZAP scan status with specific recommendations.
- 🖼️ **Evidence Lightbox Gallery**: Responsive gallery showcasing 10 high-resolution proof-of-concept evidence screenshots with full-screen lightbox preview, titles, and technical descriptions.
- ⏳ **Animated Methodology Timeline**: 8-stage step-by-step interactive timeline detailing the complete ethical assessment workflow.
- 📄 **PDF Report Viewer & Direct Download**: Modal PDF viewer and direct download link for `Vulnerability_Assessment_Report.pdf`.
- 📱 **Fully Responsive Layout**: Designed with Bootstrap 5 and flexbox/grid for mobile-first mobile, tablet, and desktop viewports.

---

## 🎨 Color Palette & Typography

| Token | Color | Hex Code |
| :--- | :--- | :--- |
| **Primary** | Neon Cyan | `#00E5FF` |
| **Secondary** | Vibrant Blue | `#2962FF` |
| **Background** | Deep Navy | `#08111F` |
| **Card Background** | Dark Gray/Navy | `#111827` |
| **Success** | Emerald Green | `#22C55E` |
| **Warning** | Amber Yellow | `#F59E0B` |
| **Danger** | Cyber Red | `#EF4444` |

- **Headings**: `Poppins`, sans-serif
- **Body Text**: `Inter`, sans-serif

---

## 📁 Directory Structure

```text
Portfolio/
├── SecureScan_Srithanmayi.html                  # Main single-page application
├── css/
│   ├── style.css               # Core design tokens, cyber grid, particle overlay & lightbox CSS
│   └── dashboard.css           # Metric cards, progress bars & chart container styles
├── js/
│   ├── main.js                 # Canvas particles engine, navbar scroll, lightbox & report modal
│   └── charts.js               # Dark-themed Chart.js configurations
├── assets/
│   ├── images/
│   ├── icons/
│   └── screenshots/            # 10 Evidence screenshots
│       ├── nmap-output.png
│       ├── browser-error.png
│       ├── network-tab.png
│       ├── request-headers.png
│       ├── security-overview.png
│       ├── cookies.png
│       ├── local-storage.png
│       ├── session-storage.png
│       ├── owasp-zap-dashboard.png
│       └── owasp-zap-alerts.png
├── report/
│   └── Vulnerability_Assessment_Report.pdf  # Compiled assessment report PDF
├── generate_assets.py          # Python asset generation utility
└── README.md                   # Project documentation
```

---

## 🚀 Getting Started & Local Development

No backend server or complex build tools are required! You can open `SecureScan_Srithanmayi.html` directly in any web browser or serve it locally.

### Using Python HTTP Server

```bash
# Navigate to the project folder
cd Portfolio

# Start a simple HTTP server on port 8000
python -m http.server 8000
```

Open your browser and visit: **`http://localhost:8000`**

---

## 🌐 Deploying to GitHub Pages

1. Initialize git and commit your files:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of SecureScan Portfolio"
   ```
2. Push your repository to GitHub.
3. In your GitHub repository, go to **Settings > Pages**.
4. Set the **Source** branch to `main` (or `master`) and directory to `/ (root)`.
5. Save changes. Your site will be published at `https://<username>.github.io/<repository-name>/`.

---

## 👨‍💻 Author Info

- **Developer**: Chintala Srithanmayi
- **Role**: Cyber Security Intern
- **Organization**: Future Interns
- **GitHub**: [thanuchintala-ux]https://github.com/thanuchintala-ux
- **LinkedIn**: [Chintala Srithanmayi]https://www.linkedin.com/in/chintala-srithanmayi-1714023aa?utm_source=share_via&utm_content=profile&utm_medium=member_android
- **Email**: thanuchintala@gmail.com
- **Program**: Future Interns Cyber Security Internship 2026
