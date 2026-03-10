from flask import Flask, render_template_string
import random

app = Flask(__name__)

# Premium & Educational UI for the Ticket Simulator
# Added "Learn More" info icons and a logic system for repetition.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Customer Ticket AI Simulator</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0f172a;
            --card-bg: #1e293b;
            --text-color: #f1f5f9;
            --accent-color: #818cf8;
            --success: #22c55e;
            --error: #ef4444;
            --warning: #f59e0b;
            --info: #38bdf8;
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 2rem;
            display: flex;
            justify-content: center;
            min-height: 100vh;
        }

        .container {
            max-width: 850px;
            width: 100%;
        }

        .header {
            text-align: center;
            margin-bottom: 2rem;
        }

        h1 { font-size: 2.8rem; color: var(--accent-color); margin: 0; font-weight: 600; }
        p.subtitle { color: #94a3b8; font-size: 1.1rem; }

        .ticket-card {
            background: var(--card-bg);
            border-radius: 20px;
            padding: 2.5rem;
            border: 1px solid #334155;
            box-shadow: 0 25px 50px -12px rgba(0,0,0,0.6);
            position: relative;
            overflow: hidden;
            animation: slideIn 0.5s ease;
        }

        @keyframes slideIn {
            from { transform: translateY(20px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }

        .status-badge {
            background: #334155;
            padding: 0.4rem 1rem;
            border-radius: 99px;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            font-weight: 600;
            color: var(--accent-color);
        }

        .description {
            font-size: 1.3rem;
            margin: 1.5rem 0;
            line-height: 1.6;
            color: #e2e8f0;
            font-style: italic;
        }

        .options-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.2rem;
            margin-top: 2rem;
        }

        .option-wrapper {
            position: relative;
        }

        .option-btn {
            background: #0f172a;
            border: 1px solid #475569;
            color: white;
            padding: 1.2rem;
            padding-right: 3rem; /* Space for info icon */
            border-radius: 12px;
            cursor: pointer;
            text-align: left;
            font-family: 'Fira Code', monospace;
            font-size: 0.95rem;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            width: 100%;
            display: block;
        }

        .option-btn:hover {
            border-color: var(--accent-color);
            background: #1e293b;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        }

        .option-btn:disabled {
            cursor: not-allowed;
            opacity: 0.7;
        }

        .info-icon {
            position: absolute;
            right: 0.8rem;
            top: 50%;
            transform: translateY(-50%);
            color: #475569;
            cursor: help;
            font-size: 1.2rem;
            transition: color 0.2s;
            background: transparent;
            border: none;
            padding: 0.5rem;
        }

        .info-icon:hover {
            color: var(--info);
        }

        .feedback {
            margin-top: 2rem;
            padding: 1.5rem;
            border-radius: 12px;
            display: none;
            line-height: 1.5;
            border-left: 5px solid transparent;
        }

        .teaching-moment {
            margin-top: 1rem;
            font-size: 0.95rem;
            color: #cbd5e1;
            background: rgba(15, 23, 42, 0.5);
            padding: 1rem;
            border-radius: 8px;
            display: none;
        }

        .score-board {
            display: flex;
            justify-content: space-around;
            margin-top: 2.5rem;
            padding: 1rem;
            background: rgba(30, 41, 59, 0.5);
            border-radius: 12px;
            border: 1px solid #334155;
        }

        .score-item { text-align: center; }
        .score-label { font-size: 0.8rem; color: #94a3b8; text-transform: uppercase; margin-bottom: 0.3rem; }
        .score-value { font-size: 1.4rem; font-weight: 600; color: var(--accent-color); }

        .solve-btn {
            background: linear-gradient(135deg, var(--accent-color), #6366f1);
            color: white;
            border: none;
            padding: 1.2rem 2rem;
            border-radius: 12px;
            width: 100%;
            font-weight: 700;
            margin-top: 1.5rem;
            cursor: pointer;
            font-size: 1.1rem;
            transition: opacity 0.3s, transform 0.2s;
        }

        .solve-btn:hover { opacity: 0.9; transform: scale(1.01); }

        /* Hidden tooltip style */
        .tooltip {
            position: absolute;
            background: #000;
            color: #fff;
            padding: 0.8rem;
            border-radius: 8px;
            font-size: 0.85rem;
            z-index: 100;
            bottom: 110%;
            right: 0;
            width: 200px;
            display: none;
            box-shadow: 0 10px 15px rgba(0,0,0,0.5);
            border: 1px solid var(--info);
        }

        .progress-bar {
            height: 6px;
            background: #334155;
            border-radius: 3px;
            margin-bottom: 2rem;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: var(--accent-color);
            width: 0%;
            transition: width 0.5s ease;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="progress-bar"><div class="progress-fill" id="progress"></div></div>
        
        <div class="header">
            <h1>🛡️ SysAdmin Master</h1>
            <p class="subtitle">The Ultimate Interactive Learning Simulator</p>
        </div>

        <div class="ticket-card" id="ticket-container">
            <span class="status-badge" id="category">INITIATING...</span>
            <div class="description" id="ticket-text">"Loading next training scenario..."</div>
            
            <p style="font-size: 0.9rem; color: #94a3b8; font-weight: 600;">CHOOSE YOUR ACTION:</p>
            <div class="options-grid" id="options"></div>

            <div id="feedback" class="feedback"></div>
            <div id="teaching" class="teaching-moment"></div>
            
            <button class="solve-btn" id="next-btn" style="display: none;" onclick="loadNext()">Proceed to Next Ticket →</button>
        </div>

        <div class="score-board">
            <div class="score-item">
                <div class="score-label">Tickets Solved</div>
                <div class="score-value" id="solved-count">0</div>
            </div>
            <div class="score-item">
                <div class="score-label">Engineer Rank</div>
                <div class="score-value" id="rank">Intern</div>
            </div>
            <div class="score-item">
                <div class="score-label">XP Points</div>
                <div class="score-value" id="xp">0</div>
            </div>
        </div>
    </div>

    <script>
        // MASSIVE Question Bank (Mixed Linux, Windows, General Networking)
        const ticketBank = [
            { id: 1, category: "LINUX - PERFORMANCE", text: "Users report that a specific Java process is consuming 100% CPU. I need to find its Process ID (PID) now.", 
              options: [
                { cmd: "top", correct: true, desc: "Displays real-time system tasks and CPU usage per process.", teach: "Always start with 'top' or 'htop' to see which PID is the culprit before taking action." },
                { cmd: "free -h", correct: false, desc: "Shows memory capacity and usage.", teach: "Memory checks won't help you find a high-CPU Process ID." },
                { cmd: "df -i", correct: false, desc: "Checks filesystem inodes.", teach: "Inodes are about file limits, not processor load." },
                { cmd: "kill -9 1", correct: false, desc: "Forcefully kills the Init process (PID 1).", teach: "NEVER kill PID 1; it will crash the entire operating system instantly!" }
              ]
            },
            { id: 2, category: "NETWORKING", text: "I can't reach our internal database at 192.168.1.50. I need to verify if the server is even online.",
              options: [
                { cmd: "ping 192.168.1.50", correct: true, desc: "Sends ICMP echo requests to verify network reachability.", teach: "Ping is the fastest way to check if a machine is responsive on the network." },
                { cmd: "nslookup db.local", correct: false, desc: "Queries DNS for domain resolution.", teach: "You already have the IP! nslookup is for resolving names to IPs." },
                { cmd: "ifconfig", correct: false, desc: "Shows YOUR local network configuration.", teach: "Checking your own IP doesn't tell you if the remote server is down." },
                { cmd: "curl -v 192.168.1.50", correct: false, desc: "Attempts to fetch a web page.", teach: "Useful, but ping is tiered lower (Tier 3) and more reliable for basic connectivity." }
              ]
            },
            { id: 3, category: "WINDOWS - SERVICES", text: "The print server is stuck. The 'Print Spooler' service might be hung on the Windows server.",
              options: [
                { cmd: "Restart-Service spooler", correct: true, desc: "PowerShell command to stop and start a service.", teach: "In Windows Admin, Restart-Service is much faster than going through the GUI Services.msc." },
                { cmd: "Get-Process spooler", correct: false, desc: "Shows processor info for the spooler.", teach: "Seeing the process is fine, but it doesn't solve the 'Restart' request." },
                { cmd: "Stop-Computer", correct: false, desc: "Shuts down the entire machine.", teach: "Don't restart the whole server just for one tiny printer service!" },
                { cmd: "tasklist", correct: false, desc: "Lists all running tasks.", teach: "Like 'top' on Linux, but doesn't handle service state changes." }
              ]
            },
            { id: 4, category: "SECURITY", text: "We found a suspicious file in /root/. I need to check which user owns it and what the permissions are.",
              options: [
                { cmd: "ls -la /root/file.sh", correct: true, desc: "Lists details including owner, group, and permissions.", teach: "The '-l' flag is critical for security audits to see 'rwx' bits and ownership." },
                { cmd: "cat /root/file.sh", correct: false, desc: "Reads the content of the file.", teach: "Dangerous! If it's a binary or malicious script, reading it doesn't tell you 'who' put it there." },
                { cmd: "chmod 777 file.sh", correct: false, desc: "Gives everyone full access.", teach: "NEVER 777 suspicious files. You're making the security breach worse!" },
                { cmd: "whoami", correct: false, desc: "Shows your current username.", teach: "Irrelevant. You need to know the FILE owners, not yourself." }
              ]
            },
            { id: 5, category: "LINUX - STORAGE", text: "A user is getting 'No space left on device' but 'df -h' says only 50% is used. What is the hidden limit?",
              options: [
                { cmd: "df -i", correct: true, desc: "Checks for Inode exhaustion.", teach: "Linux has a limit on the NUMBER of files (inodes). If you have millions of tiny files, you'll run out of inodes before disk space." },
                { cmd: "du -sh /var", correct: false, desc: "Shows disk usage of a directory.", teach: "This just confirms usage, it doesn't show the inode 'hidden' limit." },
                { cmd: "lsblk", correct: false, desc: "Lists block devices like hard drives.", teach: "Useful for hardware, but not for logical file limits." },
                { cmd: "mount -a", correct: false, desc: "Mounts all filesystems.", teach: "Won't fix a full drive or inode exhaustion." }
              ]
            },
            { id: 6, category: "WINDOWS - NETWORK", text: "I need to find the local IP address and Gateway of this Windows machine through the command line.",
              options: [
                { cmd: "ipconfig", correct: true, desc: "Displays all current TCP/IP network configuration.", teach: "Standard Windows command for network troubleshooting." },
                { cmd: "ifconfig", correct: false, desc: "The Linux equivalent of ipconfig.", teach: "This won't work in a standard Windows Command Prompt or PowerShell." },
                { cmd: "tracert 8.8.8.8", correct: false, desc: "Traces the path to an external IP.", teach: "Shows the route, but doesn't display your local adapter settings directly." },
                { cmd: "Get-NetIPAddress", correct: false, desc: "Advanced PowerShell command for IPs.", teach: "Technically correct in PS, but 'ipconfig' is the universal answer for standard sysadmin tasks." }
              ]
            },
            { id: 7, category: "LINUX - LOGS", text: "The web server crashed 5 minutes ago. I need to see the LAST 50 lines of the error log to see why.",
              options: [
                { cmd: "tail -n 50 error.log", correct: true, desc: "Shows the last N lines of a file.", teach: "Always use 'tail' for logs. 'cat' or 'vi' on huge log files can freeze your terminal." },
                { cmd: "grep 'error' log.txt", correct: false, desc: "Searches for a string.", teach: "Good, but doesn't guarantee you'll see the RECENT crash info specifically." },
                { cmd: "head -n 50 error.log", correct: false, desc: "Shows the FIRST lines of a file.", teach: "You want the LATEST errors, not the errors from 3 years ago!" },
                { cmd: "rm error.log", correct: false, desc: "Deletes the logs.", teach: "Deleting evidence is the worst way to troubleshoot a crash!" }
              ]
            },
            { id: 8, category: "SSH - CONNECTION", text: "I'm trying to SSH into a server, but it says 'Permission denied (publickey)'. What should I check locally?",
              options: [
                { cmd: "ssh-add -l", correct: true, desc: "Lists fingerprinted keys currently in the SSH agent.", teach: "If your key isn't in the agent, the server can't verify your identity." },
                { cmd: "chmod 777 ~/.ssh", correct: false, desc: "Gives world-access to your keys.", teach: "SSH will actually REJECT keys that are too accessible. Security first!" },
                { cmd: "ping server.com", correct: false, desc: "Tests network connectivity.", teach: "The server responded with 'denied', so you are connected already. It's an auth issue." },
                { cmd: "ssh -p 8080 user@host", correct: false, desc: "Connects on a custom port.", teach: "Wrong port would give 'Timeout', not 'Permission denied'." }
              ]
            },
            { id: 9, category: "DOCKER", text: "A container is constantly restarting. How do I see the error message it is outputting?",
              options: [
                { cmd: "docker logs <container_id>", correct: true, desc: "Fetches the logs of a container.", teach: "Container logs capture stdout/stderr which usually contains the crash Reason." },
                { cmd: "docker ps", correct: false, desc: "List running containers.", teach: "This shows IT IS restarting, but not WHY it is restarting." },
                { cmd: "docker stats", correct: false, desc: "Live stream of resource usage.", teach: "You can't see resource usage if the process crashes instantly." },
                { cmd: "docker exec -it <id> bash", correct: false, desc: "Opens a shell inside the container.", teach: "If the container is crashing/restarting, you can't enter it!" }
              ]
            },
            { id: 10, category: "CRON - AUTOMATION", text: "My backup script isn't running at midnight. How do I check the scheduled tasks for the 'backup' user?",
              options: [
                { cmd: "crontab -u backup -l", correct: true, desc: "Lists cron jobs for a specific user.", teach: "Always check the specific user's crontab. System crons and user crons are separate." },
                { cmd: "ls /etc/cron.daily", correct: false, desc: "Shows daily system jobs.", teach: "The user might have a custom crontab not in /etc/cron.daily." },
                { cmd: "systemctl restart cron", correct: false, desc: "Restarts the cron daemon.", teach: "Restarting doesn't help if the schedule itself is missing or wrong." },
                { cmd: "cat /etc/passwd", correct: false, desc: "Lists users.", teach: "This doesn't show scheduled tasks." }
              ]
            },
            { id: 11, category: "FIREWALL", text: "We just enabled the firewall, and now users can't reach the web server on Port 80. Fix it!",
              options: [
                { cmd: "ufw allow 80/tcp", correct: true, desc: "Allows incoming traffic on Port 80.", teach: "When enabling firewalls, you must explicitly whitelist services like HTTP (80) or HTTPS (443)." },
                { cmd: "ufw status", correct: false, desc: "Shows firewall status.", teach: "Good to see it's active, but doesn't fix the block." },
                { cmd: "iptables -F", correct: false, desc: "Flushes all rules.", teach: "Too dangerous! This removes ALL security rules, which is high risk." },
                { cmd: "systemctl stop ufw", correct: false, desc: "Disables the firewall.", teach: "Turning off security is a bad fix for an interview answer." }
              ]
            },
            { id: 12, category: "DATA INTEGRITY", text: "A database file seems corrupted. I need to calculate its SHA256 checksum to compare it with the original.",
              options: [
                { cmd: "sha256sum db_file", correct: true, desc: "Computes the SHA256 hash.", teach: "Checksums are the industry standard for verifying file integrity." },
                { cmd: "ls -s db_file", correct: false, desc: "Shows file size.", teach: "Size can stay the same even if data inside is corrupted." },
                { cmd: "cat db_file", correct: false, desc: "Prints file content.", teach: "You can't 'see' corruption in a large binary database file." },
                { cmd: "file db_file", correct: false, desc: "Identifies file type.", teach: "This only tells you it's a 'data' file, not if it's healthy." }
              ]
            },
            { id: 13, category: "ENVIRONMENT", text: "A developer says a script works when they run it, but fails when Cron runs it. What check is most likely needed?",
              options: [
                { cmd: "env", correct: true, desc: "Shows environmental variables.", teach: "Cron often has a different $PATH than your interactive shell. Check the environment!" },
                { cmd: "history", correct: false, desc: "Shows command history.", teach: "History is user-specific and unrelated to Cron's environment." },
                { cmd: "whoami", correct: false, desc: "Identifies current user.", teach: "Unlikely the issue if permission isn't the primary error." },
                { cmd: "echo $USER", correct: false, desc: "Prints user variable.", teach: "Too narrow. You need the whole $PATH or $HOME." }
              ]
            },
            { id: 14, category: "LINUX - USER MGMT", text: "A former employee's account 'dev_user' needs to be deleted, along with their home directory.",
              options: [
                { cmd: "userdel -r dev_user", correct: true, desc: "Deletes user and their home directory.", teach: "The '-r' (recursive/remove) flag is crucial for cleaning up files." },
                { cmd: "rm -rf /home/dev_user", correct: false, desc: "Only deletes the directory.", teach: "The user still exists in /etc/passwd! Always use userdel." },
                { cmd: "passwd -l dev_user", correct: false, desc: "Locks the password.", teach: "Good for temporary suspension, but doesn't meet the 'Delete' requirement." },
                { cmd: "killall dev_user", correct: false, desc: "Kills their processes.", teach: "Doesn't delete the account or files." }
              ]
            },
            { id: 15, category: "DISK UTILS", text: "I suspect a hardware failure on the disk /dev/sdb. How do I check its health using SMART data?",
              options: [
                { cmd: "smartctl -a /dev/sdb", correct: true, desc: "Retrieves SMART health reports.", teach: "SMART is the self-monitoring system for hard drives. It can predict failures." },
                { cmd: "fdisk -l", correct: false, desc: "Lists partitions.", teach: "Partitions are logical; SMART is physical health." },
                { cmd: "df -h", correct: false, desc: "Shows disk usage.", teach: "A failing disk can still report the correct usage until it dies." },
                { cmd: "fsck /dev/sdb", correct: false, desc: "Check/Repair filesystem.", teach: "Fsck is for logical file errors, and can actually kill a failing physical drive faster." }
              ]
            },
            { id: 16, category: "NETWORK PORTS", text: "The security team wants to know which processes are currently listening on Port 443.",
              options: [
                { cmd: "ss -tulpn | grep :443", correct: true, desc: "Shows socket statistics with process names.", teach: "'ss' is the modern replacement for 'netstat'. Use it with '-p' to see which PID is listening." },
                { cmd: "nmap localhost", correct: false, desc: "Scans for open ports.", teach: "Good for external scanning, but 'ss' is faster and shows the actual PID locally." },
                { cmd: "ps aux", correct: false, desc: "Lists all processes.", teach: "You'd have to manually search every process. Too slow!" },
                { cmd: "cat /etc/services", correct: false, desc: "Lists standard ports.", teach: "This only shows what Port 443 is *supposed* to be (HTTPS), not who is using it." }
              ]
            },
            { id: 17, category: "NGINX - WEB SERVER", text: "I just edited the Nginx config file, but I don't want to restart the service until I'm sure there are no typos.",
              options: [
                { cmd: "nginx -t", correct: true, desc: "Tests the configuration file syntax.", teach: "Always 'test' before 'reloading'. A single typo in Nginx can bring down all your sites." },
                { cmd: "systemctl reload nginx", correct: false, desc: "Gracefully reloads config.", teach: "If there's a typo, this might fail and leave your server in a broken state." },
                { cmd: "cat /etc/nginx/nginx.conf", correct: false, desc: "Prints the config.", teach: "Printing it doesn't verify the logic or syntax." },
                { cmd: "tail /var/log/nginx/error.log", correct: false, desc: "Shows latest errors.", teach: "Errors only appear AFTER you try to use the broken config." }
              ]
            },
            { id: 18, category: "DATABASE - MYSQL", text: "The database is refusing connections. I need to see if the MySQL service is actually active.",
              options: [
                { cmd: "systemctl status mysql", correct: true, desc: "Checks the service state.", teach: "The first step in any DB issue is checking if the daemon is even alive." },
                { cmd: "mysql -u root -p", correct: false, desc: "Attempts to log in.", teach: "If the service is down, this will just time out. Status is faster for diagnosis." },
                { cmd: "show databases;", correct: false, desc: "SQL command to list DBs.", teach: "You can't run SQL if you aren't connected to the service!" },
                { cmd: "top", correct: false, desc: "Shows system usage.", teach: "Won't identify service-specific crashes." }
              ]
            },
            { id: 19, category: "DNS - NETWORKING", text: "A user says 'google.com' isn't loading, but they can ping '8.8.8.8'. What is broken?",
              options: [
                { cmd: "cat /etc/resolv.conf", correct: true, desc: "Shows the DNS resolver configuration.", teach: "If you can ping IPs but not names, your DNS settings in resolv.conf are likely wrong." },
                { cmd: "ping google.com", correct: false, desc: "Tests connectivity.", teach: "The user already told you this fails! Don't repeat the failure." },
                { cmd: "ip addr", correct: false, desc: "Shows IP address.", teach: "Connection works (ping 8.8.8.8), so the local IP is fine." },
                { cmd: "route -n", correct: false, desc: "Shows routing table.", teach: "The route is fine if pinging IPs works." }
              ]
            },
            { id: 20, category: "PROCESS CONTROL", text: "A script is stuck in a loop and ignoring 'Ctrl+C'. I need to kill it IMMEDIATELY by Force.",
              options: [
                { cmd: "kill -9 <PID>", correct: true, desc: "Sends SIGKILL (forced kill).", teach: "-9 is the nuclear option. It tells the kernel to stop the process without asking it to clean up." },
                { cmd: "kill -15 <PID>", correct: false, desc: "Sends SIGTERM (clean stop).", teach: "The script is ignoring you! -15 asks nicely; you need to be forceful." },
                { cmd: "pkill script.sh", correct: false, desc: "Kills by name.", teach: "Effective, but usually sends -15. Force is safer when it's stuck." },
                { cmd: "exit", correct: false, desc: "Logs you out.", teach: "Leaving the terminal won't stop the runaway script!" }
              ]
            },
            { id: 21, category: "BACKUP - COMPRESSION", text: "I need to compress the entire /var/www/ directory into a single '.tar.gz' file for backup.",
              options: [
                { cmd: "tar -czvf backup.tar.gz /var/www/", correct: true, desc: "Create, Zip, Verbose, File.", teach: "The 'c' is for create and 'z' is for Gzip compression. Standard Linux backup tool." },
                { cmd: "zip backup.zip /var/www/", correct: false, desc: "Standard Zip tool.", teach: "Zip doesn't always preserve Linux-specific file permissions as well as Tar." },
                { cmd: "gzip /var/www/", correct: false, desc: "Compresses files.", teach: "Gzip can't compress folders directly; it only compresses single files." },
                { cmd: "cp -r /var/www/ /backup/", correct: false, desc: "Copies directory.", teach: "This copies it, but doesn't 'compress' it into one file." }
              ]
            },
            { id: 22, category: "LINUX - KERNEL", text: "I need to see which hardware modules (drivers) are currently loaded in the Linux kernel.",
              options: [
                { cmd: "lsmod", correct: true, desc: "Lists all loaded kernel modules.", teach: "Essential for debugging hardware issues like WiFi or GPU drivers." },
                { cmd: "dmesg | tail", correct: false, desc: "Shows kernel ring buffer.", teach: "Shows logs, but doesn't give a structured list of loaded drivers." },
                { cmd: "uname -a", correct: false, desc: "Shows kernel version.", teach: "Tells you the version, but not which modules are active." },
                { cmd: "cat /proc/cpuinfo", correct: false, desc: "Shows CPU details.", teach: "Hardware info, but not driver/module info." }
              ]
            },
            { id: 23, category: "SECURITY - SSH", text: "To secure the server, I want to disable Root login via SSH entirely.",
              options: [
                { cmd: "nano /etc/ssh/sshd_config", correct: true, desc: "Editing the SSH daemon configuration.", teach: "You must set 'PermitRootLogin no' in this file to prevent bots from brute-forcing your root account." },
                { cmd: "passwd -l root", correct: false, desc: "Locks root password.", teach: "This stops password logins, but doesn't stop SSH keys. Config is safer." },
                { cmd: "ufw block 22", correct: false, desc: "Blocks SSH entirely.", teach: "Don't lock yourself out! Just disable root, not the whole service." },
                { cmd: "exit", correct: false, desc: "Logout.", teach: "Doesn't change any security settings." }
              ]
            },
            { id: 24, category: "LOG ROTATION", text: "The /var/log/syslog is 50GB and filling the disk! I need to manually clear its content without deleting the file.",
              options: [
                { cmd: "> /var/log/syslog", correct: true, desc: "Truncates the file to zero bytes.", teach: "The '>' symbol empties the file while keeping it in existence, which keeps loggers happy." },
                { cmd: "rm /var/log/syslog", correct: false, desc: "Deletes the file.", teach: "NEVER delete active log files. The system may stop logging until you reboot or recreate it." },
                { cmd: "cat /dev/null", correct: false, desc: "Prints nothing.", teach: "Doesn't affect the file unless you redirect it." },
                { cmd: "nano /var/log/syslog", correct: false, desc: "Edits the log.", teach: "Opening a 50GB file in Nano will crash your terminal!" }
              ]
            },
            { id: 25, category: "NETWORK - TRACING", text: "I can reach the gateway, but I can't reach a remote server. I need to see exactly WHICH router is dropping my packets.",
              options: [
                { cmd: "traceroute google.com", correct: true, desc: "Shows every 'hop' between you and the destination.", teach: "Traceroute identifies if the failure is inside your network or at an external ISP." },
                { cmd: "ping -c 10 google.com", correct: false, desc: "Tests latency.", teach: "Ping tells you it failed, but not WHERE it failed." },
                { cmd: "mtr google.com", correct: false, desc: "Live traceroute + ping.", teach: "MTR is better, but 'traceroute' is the fundamental answer in interviews." },
                { cmd: "curl -I google.com", correct: false, desc: "Fetches HTTP headers.", teach: "Won't work if the packet can't even reach the destination IP." }
              ]
            }
        ];

        let failedQueue = [];
        let solvedIds = [];
        let score = 0;
        let xp = 0;
        let currentTicket = null;
        let history = []; // Tracks recent question IDs to avoid repeats

        function updateUI() {
            document.getElementById('solved-count').innerText = score;
            document.getElementById('xp').innerText = xp;
            
            // Rank Logic
            const rank = document.getElementById('rank');
            if (xp > 2000) rank.innerText = "Sudo King";
            else if (xp > 1200) rank.innerText = "Senior Architect";
            else if (xp > 600) rank.innerText = "Lead Engineer";
            else if (xp > 300) rank.innerText = "System Admin";
            else if (xp > 100) rank.innerText = "Junior Admin";
            else rank.innerText = "Intern";

            // Progress bar
            const prog = (solvedIds.length / ticketBank.length) * 100;
            document.getElementById('progress').style.width = prog + "%";
        }

        function loadNext() {
            document.getElementById('feedback').style.display = 'none';
            document.getElementById('teaching').style.display = 'none';
            document.getElementById('next-btn').style.display = 'none';

            // 1. High priority: Reinforce knowledge if they failed recently
            if (failedQueue.length > 0 && Math.random() > 0.4) { 
                currentTicket = failedQueue.shift();
            } else {
                // 2. Pick a new question that hasn't been solved AND isn't in recent history
                let available = ticketBank.filter(t => !solvedIds.includes(t.id) && !history.includes(t.id));
                
                // 3. If no totally new questions, broaden search to just not-recent
                if (available.length === 0) {
                    available = ticketBank.filter(t => !history.slice(-5).includes(t.id)); 
                }

                // 4. Ultimate fallback (safety first)
                if (available.length === 0) {
                    available = ticketBank;
                }

                currentTicket = available[Math.floor(Math.random() * available.length)];
            }

            // Update history to prevent repeating this one too soon
            history.push(currentTicket.id);
            if (history.length > 10) history.shift(); 

            document.getElementById('category').innerText = currentTicket.category;
            document.getElementById('ticket-text').innerText = `"${currentTicket.text}"`;
            
            const optionsDiv = document.getElementById('options');
            optionsDiv.innerHTML = '';
            
            // SHUFFLE OPTIONS to prevent the first option always being correct
            let shuffledOptions = [...currentTicket.options].sort(() => Math.random() - 0.5);

            shuffledOptions.forEach((opt, index) => {
                const wrapper = document.createElement('div');
                wrapper.className = 'option-wrapper';
                
                const btn = document.createElement('button');
                btn.className = 'option-btn';
                btn.innerText = opt.cmd;
                btn.onclick = (e) => handleAnswer(opt, btn);
                
                // Info Tooltip Button
                const info = document.createElement('button');
                info.className = 'info-icon';
                info.innerHTML = 'ⓘ';
                info.title = "Explain this command";
                
                const tooltip = document.createElement('div');
                tooltip.className = 'tooltip';
                tooltip.innerText = opt.desc;
                
                info.onclick = (e) => {
                    e.stopPropagation();
                    tooltip.style.display = tooltip.style.display === 'block' ? 'none' : 'block';
                };
                
                wrapper.appendChild(btn);
                wrapper.appendChild(info);
                wrapper.appendChild(tooltip);
                optionsDiv.appendChild(wrapper);
            });
        }

        function handleAnswer(opt, btn) {
            const feedback = document.getElementById('feedback');
            const teaching = document.getElementById('teaching');
            feedback.style.display = 'block';
            teaching.style.display = 'block';
            
            // Disable all inputs
            document.querySelectorAll('.option-btn').forEach(b => b.disabled = true);
            document.querySelectorAll('.info-icon').forEach(b => b.hidden = true);

            if (opt.correct) {
                feedback.innerText = "✅ CORRECT! " + opt.teach;
                feedback.style.backgroundColor = "rgba(34, 197, 94, 0.1)";
                feedback.style.borderColor = "var(--success)";
                feedback.style.color = "var(--success)";
                
                score++;
                xp += 50;
                solvedIds.push(currentTicket.id);
                document.getElementById('next-btn').style.display = 'block';
                updateUI();
            } else {
                feedback.innerText = "❌ INCORRECT.";
                feedback.style.backgroundColor = "rgba(239, 68, 68, 0.1)";
                feedback.style.borderColor = "var(--error)";
                feedback.style.color = "var(--error)";
                
                teaching.innerHTML = `<strong>TEACHING MOMENT:</strong><br>${opt.teach}<br><br><em>Note: This ticket will return later in your training to ensure you've mastered it.</em>`;
                
                // Add to failed queue for reinforcement
                if (!failedQueue.find(t => t.id === currentTicket.id)) {
                    failedQueue.push(currentTicket);
                }
                
                xp = Math.max(0, xp - 10); // Penalty for failure
                updateUI();
                
                // Allow them to try again after a brief pause
                setTimeout(() => {
                    document.getElementById('next-btn').innerText = "Try Next Scenario";
                    document.getElementById('next-btn').style.display = 'block';
                }, 1000);
            }
        }

        // Initial Load
        loadNext();
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
