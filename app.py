from flask import Flask, render_template_string
import subprocess
import os

app = Flask(__name__)

# Basic CSS for a premium look
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Server Guardian Dashboard</title>
    <style>
        :root {
            --bg-color: #0f172a;
            --card-bg: #1e293b;
            --text-color: #f8fafc;
            --accent-color: #38bdf8;
            --success-color: #4ade80;
            --danger-color: #f87171;
            --border-color: #334155;
        }
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 2rem;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .container {
            max-width: 900px;
            width: 100%;
        }

        header {
            text-align: center;
            margin-bottom: 2rem;
        }

        h1 {
            font-size: 2.5rem;
            color: var(--accent-color);
            margin-bottom: 0.5rem;
        }

        .status-card {
            background-color: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            white-space: pre-wrap;
            font-family: 'Fira Code', 'Courier New', monospace;
            font-size: 0.9rem;
            overflow-x: auto;
            line-height: 1.5;
        }

        .refresh-btn {
            background-color: var(--accent-color);
            color: #000;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, background-color 0.2s;
            margin-top: 1.5rem;
        }

        .refresh-btn:hover {
            background-color: #7dd3fc;
            transform: scale(1.02);
        }

        .refresh-btn:active {
            transform: scale(0.98);
        }

        .badge {
            display: inline-block;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: bold;
            text-transform: uppercase;
        }

        .badge-live { background-color: var(--success-color); color: #064e3b; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🛡️ Server Guardian</h1>
            <p>Real-time Linux Monitoring System</p>
            <span class="badge badge-live">Live System Data</span>
        </header>

        <div class="status-card">{{ output }}</div>

        <div style="text-align: center;">
            <button class="refresh-btn" onclick="window.location.reload()">Manual Refresh</button>
        </div>
    </div>
</body>
</html>
"""

import platform

@app.route("/")
def home():
    try:
        if platform.system() == "Windows":
            # Run PowerShell script for Windows
            result = subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File', './server_monitor.ps1'], capture_output=True, text=True)
        else:
            # Run Bash script for Linux/macOS
            result = subprocess.run(['bash', './server_monitor.sh'], capture_output=True, text=True)
        
        output = result.stdout if result.stdout else result.stderr
    except Exception as e:
        output = f"Error executing monitoring script: {str(e)}"
    
    return render_template_string(HTML_TEMPLATE, output=output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
