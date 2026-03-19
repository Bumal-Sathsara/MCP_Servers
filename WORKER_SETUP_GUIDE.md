# Worker PC Setup Guide
## Complete Installation Instructions for System Monitoring Worker

**Version:** 1.0  
**Last Updated:** February 8, 2026  
**Purpose:** This guide provides step-by-step instructions to set up a worker PC for remote system monitoring via MCP (Model Context Protocol).

---

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Step 1: Install Python](#step-1-install-python)
3. [Step 2: Install uv Package Manager](#step-2-install-uv-package-manager)
4. [Step 3: Copy Worker Files](#step-3-copy-worker-files)
5. [Step 4: Create Virtual Environment](#step-4-create-virtual-environment)
6. [Step 5: Install Dependencies](#step-5-install-dependencies)
7. [Step 6: Configure Windows Firewall](#step-6-configure-windows-firewall)
8. [Step 7: Get IP Address](#step-7-get-ip-address)
9. [Step 8: Run the Worker Server](#step-8-run-the-worker-server)
10. [Step 9: Verify Connection](#step-9-verify-connection)
11. [Step 10: Add Worker to Manager](#step-10-add-worker-to-manager)
12. [Troubleshooting](#troubleshooting)

---

## Prerequisites

**Required:**
- Windows 10 or Windows 11
- Administrator access (for firewall configuration)
- Network connection (same network as manager PC)
- At least 100MB free disk space

**Estimated Time:** 15-20 minutes

---

## Step 1: Install Python

### 1.1 Check if Python is Already Installed

Open **PowerShell** and run:
```powershell
python --version
```

**Expected Output:**
```
Python 3.x.x
```

If you see this, skip to [Step 2](#step-2-copy-worker-file).

### 1.2 Download Python (if needed)

1. Visit: https://www.python.org/downloads/
2. Download **Python 3.11** or newer
3. Run the installer
4. ✅ **IMPORTANT:** Check "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete
7. Click "Close"

### 1.3 Verify Python Installation

Open a **new PowerShell** window and run:
```powershell
python --version
pip --version
```

Both commands should show version numbers.

---

## Step 2: Install uv Package Manager

### 2.1 What is uv?

`uv` is a fast Python package manager that handles dependencies and virtual environments. This project uses `uv` to manage packages.

### 2.2 Install uv

Open **PowerShell** and run:

```powershell
pip install uv
```

**Expected Output:**
```
Collecting uv
  Downloading uv-x.x.x-py3-none-any.whl
...
Successfully installed uv-x.x.x
```

### 2.3 Verify uv Installation

```powershell
uv --version
```

**Expected Output:**
```
uv x.x.x
```

---

## Step 3: Copy Worker Files

### 3.1 Create Working Directory

```powershell
mkdir C:\WorkerMonitor
cd C:\WorkerMonitor
```

### 3.2 Copy Worker Files

1. Copy the following files to `C:\WorkerMonitor\`:
   - `get_worker_info.py` (main worker script)
   - `pyproject.toml` (dependency configuration)
2. You can use USB drive, email, or network share
3. Verify the files are in place:

```powershell
dir C:\WorkerMonitor
```

**Expected Output:**
```
    Directory: C:\WorkerMonitor

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----          2/8/2026   3:45 PM           4567 get_worker_info.py
-a----          2/8/2026   3:45 PM            289 pyproject.toml
```

---

## Step 4: Create Virtual Environment

### 4.1 Why Virtual Environment?

A virtual environment keeps this project's dependencies separate from other Python projects on your computer. This prevents conflicts and makes installation cleaner.

### 4.2 Create and Activate Virtual Environment

Open **PowerShell** and run:

```powershell
cd C:\WorkerMonitor
uv venv
```

**Expected Output:**
```
Using Python 3.11.x interpreter at: C:\...
Creating virtualenv at: .venv
Activate with: .venv\Scripts\activate
```

### 4.3 What Just Happened?

- Created a `.venv` folder in `C:\WorkerMonitor\`
- This folder contains an isolated Python environment
- All packages will be installed here

**Note:** You don't need to manually activate the virtual environment when using `uv run` commands (which we'll use later).

---

## Step 5: Install Dependencies

### 5.1 Install Required Python Packages

Open **PowerShell** and run:

```powershell
cd C:\WorkerMonitor
uv sync
```

**What does this do?**
- Reads `pyproject.toml` to see what packages are needed
- Downloads and installs all required packages (psutil, uvicorn, starlette, sse-starlette, mcp)
- Installs them in the virtual environment (`.venv` folder)

**Expected Output:**
```
Resolved XX packages in XXXms
Built 1 package in XXXms
Installed XX packages in XXXms
 + mcp==x.x.x
 + psutil==x.x.x
 + sse-starlette==x.x.x
 + starlette==x.x.x
 + uvicorn==x.x.x
 ...
```

### 5.2 Verify Installation

```powershell
uv pip list | Select-String "psutil|uvicorn|starlette|mcp"
```

**Expected Output:**
```
mcp               x.x.x
psutil            x.x.x
sse-starlette     x.x.x
starlette         x.x.x
uvicorn           x.x.x
```

---

## Step 6: Configure Windows Firewall

### 4.1 Create Firewall Rule (Method 1 - PowerShell)

Open **PowerShell as Administrator** and run:

```powershell
New-NetFirewallRule -DisplayName "MCP Worker Port 8000" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
```

**Expected Output:**
```
Name                  : {GUID}
DisplayName           : MCP Worker Port 8000
Description           :
DisplayGroup          :
Group                 :
Enabled               : True
Profile               : Any
Platform              : {}
Direction             : Inbound
Action                : Allow
EdgeTraversalPolicy   : Block
...
```

### 4.2 Alternative: Create Firewall Rule (Method 2 - GUI)

If PowerShell method fails, use Windows Defender Firewall:

1. Press `Win + R`
2. Type `wf.msc` and press Enter
3. Click **Inbound Rules** → **New Rule**
4. Select **Port** → Click **Next**
5. Select **TCP** → Enter **8000** in Specific local ports → Click **Next**
6. Select **Allow the connection** → Click **Next**
7. Check **Domain**, **Private**, **Public** → Click **Next**
8. Name: **MCP Worker Port 8000** → Click **Finish**

### 4.3 Verify Firewall Rule

```powershell
Get-NetFirewallRule -DisplayName "MCP Worker Port 8000" | Select-Object DisplayName, Enabled, Direction, Action
```

**Expected Output:**
```
DisplayName              Enabled Direction Action
-----------              ------- --------- ------
MCP Worker Port 8000     True    Inbound   Allow
```

---

## Step 7: Get IP Address

### 5.1 Find Your IP Address

```powershell
ipconfig | Select-String "IPv4"
```

**Example Output:**
```
   IPv4 Address. . . . . . . . . . . : 192.168.1.150
```

### 5.2 Record Your IP Address

**Write down this IP address!** You'll need it for the manager PC.

Example: `192.168.1.150`

---

## Step 8: Run the Worker Server

### 8.1 Start the Worker

```powershell
cd C:\WorkerMonitor
uv run python get_worker_info.py
```

**What does `uv run` do?**
- Automatically uses the virtual environment (`.venv`)
- Runs the Python script with all the installed dependencies
- No need to manually activate the virtual environment

### 8.2 Verify Successful Start

**Expected Output:**
```
==================================================
Worker is active at port 8000
Listening on all network interfaces (0.0.0.0:8000)
==================================================
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

✅ **Success!** The worker is now running and waiting for connections.

### 8.3 Keep This Window Open

**IMPORTANT:** Do not close this PowerShell window! The worker must keep running to receive monitoring requests.

---

## Step 9: Verify Connection

### 9.1 Test from Worker PC (Self-Test)

Open a **new PowerShell window** (keep the worker running in the other window):

```powershell
curl http://localhost:8000/sse
```

**Expected Result:** The command completes without error (may show blank output - this is normal).

### 9.2 Test from Manager PC

On the **manager PC**, run:

```powershell
curl http://192.168.1.150:8000/sse
```

Replace `192.168.1.150` with your worker's actual IP address.

**Expected Result:** Command completes without connection errors.

**If connection fails:**
- Verify worker is still running
- Verify firewall rule is enabled
- Verify both PCs are on the same network
- See [Troubleshooting](#troubleshooting) section

---

## Step 10: Add Worker to Manager

### 10.1 Provide Information to Manager

Give the manager PC administrator:
- **Worker Name:** (e.g., "Office PC", "Lab Machine")
- **IP Address:** (from Step 5, e.g., `192.168.1.150`)
- **Port:** `8000`

### 10.2 Manager Will Add to Configuration

The manager will add your worker to `manager_live.py`:

```python
REAL_WORKERS = [
    {"name": "Friend's Laptop", "ip": "10.112.207.118", "port": 8000},
    {"name": "Your PC Name", "ip": "192.168.1.150", "port": 8000},  # Your worker
]
```

### 10.3 Test from Claude

The manager can now ask Claude:
- "Test worker connection"
- "Get all workers status"
- "Show me system metrics for all workers"

---

## Troubleshooting

### Problem: Python or uv not found

**Error:**
```
'python' is not recognized as an internal or external command
```
or
```
'uv' is not recognized as an internal or external command
```

**Solution:**
1. Reinstall Python with "Add to PATH" checked (Step 1)
2. Reinstall uv: `pip install uv` (Step 2)
3. Close and reopen PowerShell to refresh PATH

---

### Problem: Port 8000 already in use

**Error:**
```
ERROR: [Errno 10048] Only one usage of each socket address is normally permitted
```

**Solution:**
1. Check if another instance is running:
   ```powershell
   netstat -ano | findstr :8000
   ```
2. Kill the process:
   ```powershell
   taskkill /PID <ProcessID> /F
   ```
3. Or change port in `get_worker_info.py` (and inform manager)

---

### Problem: Connection timeout from manager

**Error:** Manager PC cannot connect to worker

**Solution:**
1. Verify worker is running (Step 8)
2. Verify firewall rule (Step 6 - section 6.3)
3. Test self-connection (Step 9.1)
4. Verify same network:
   ```powershell
   ping <ManagerIP>
   ```
5. Temporarily disable firewall to test:
   ```powershell
   Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False
   # Test connection, then re-enable:
   Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True
   ```

---

### Problem: Dependencies installation fails

**Error:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solution:**
1. Make sure you have `pyproject.toml` file in the directory
2. Try updating uv:
   ```powershell
   pip install --upgrade uv
   ```
3. Run sync again:
   ```powershell
   cd C:\WorkerMonitor
   uv sync
   ```

---

### Problem: Permission denied

**Error:**
```
PermissionError: [WinError 5] Access is denied
```

**Solution:**
1. Run PowerShell as Administrator
2. Make sure no other program is using the `.venv` folder
3. Delete `.venv` folder and try again:
   ```powershell
   Remove-Item -Recurse -Force .venv
   uv venv
   uv sync
   ```

---

## Running Worker on Startup (Optional)

### Create Startup Batch File

1. Create `C:\WorkerMonitor\start_worker.bat`:
```batch
@echo off
cd C:\WorkerMonitor
uv run python get_worker_info.py
pause
```

2. Create shortcut in Startup folder:
   - Press `Win + R`
   - Type `shell:startup` and press Enter
   - Right-click → New → Shortcut
   - Browse to `C:\WorkerMonitor\start_worker.bat`
   - Name it "Worker Monitor"
   - Click Finish

Worker will now start automatically when PC boots.

---

## Security Notes

### Network Security
- Worker listens on `0.0.0.0:8000` (all network interfaces)
- Only accessible within local network
- Uses HTTP (not HTTPS) - suitable for trusted networks only
- No authentication required - ensure network is secure

### Firewall
- Only port 8000 TCP is opened
- Inbound connections only
- Can be restricted to specific IPs if needed

### Data Privacy
- Worker exposes system metrics only (CPU, RAM, disk, network)
- No access to files or personal data
- No remote command execution capability

---

## Maintenance

### Stopping the Worker
Press `Ctrl + C` in the PowerShell window running the worker.

### Updating the Worker
1. Stop the worker (Ctrl + C)
2. Replace `get_worker_info.py` with new version
3. Restart the worker

### Checking Worker Status
```powershell
netstat -ano | findstr :8000
```
If you see a listening connection on port 8000, worker is running.

---

## Support Information

**Project:** MCP Worker System Monitoring  
**File:** get_worker_info.py  
**Port:** 8000  
**Protocol:** HTTP + SSE (Server-Sent Events)

**For Issues:**
1. Check all steps in this guide
2. Review troubleshooting section
3. Verify network connectivity
4. Check Windows Firewall settings

---

## Summary Checklist

Before contacting manager, verify:

- ✅ Python 3.11+ installed and in PATH
- ✅ uv package manager installed (`uv --version`)
- ✅ Virtual environment created (`.venv` folder exists)
- ✅ Dependencies installed (`uv pip list`)
- ✅ Firewall rule created and enabled
- ✅ IP address recorded
- ✅ Worker running without errors (using `uv run python get_worker_info.py`)
- ✅ Self-test successful (`curl localhost:8000/sse`)
- ✅ Connection from manager PC successful

---

**End of Worker Setup Guide**
