# Manager PC Setup Guide
## Complete Installation Instructions for MCP Worker System Monitor Manager

**Version:** 1.0  
**Last Updated:** February 8, 2026  
**Purpose:** This guide provides step-by-step instructions to set up the manager PC that monitors worker machines through Claude Desktop using MCP (Model Context Protocol).

---

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Step 1: Install Python](#step-1-install-python)
3. [Step 2: Install uv Package Manager](#step-2-install-uv-package-manager)
4. [Step 3: Install Claude Desktop](#step-3-install-claude-desktop)
5. [Step 4: Copy Manager Files](#step-4-copy-manager-files)
6. [Step 5: Create Virtual Environment](#step-5-create-virtual-environment)
7. [Step 6: Install Dependencies](#step-6-install-dependencies)
8. [Step 7: Configure Worker List](#step-7-configure-worker-list)
9. [Step 8: Configure Claude Desktop](#step-8-configure-claude-desktop)
10. [Step 9: Test Connection](#step-9-test-connection)
11. [Step 10: Use with Claude](#step-10-use-with-claude)
12. [Managing Multiple Workers](#managing-multiple-workers)
13. [Removing Demo Data](#removing-demo-data)
14. [Troubleshooting](#troubleshooting)

---

## Prerequisites

**Required:**
- Windows 10 or Windows 11
- Claude Desktop application
- Network connection (same network as worker PCs)
- At least 200MB free disk space
- At least one worker PC already set up (see WORKER_SETUP_GUIDE.md)

**Estimated Time:** 20-30 minutes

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

If you see this, skip to [Step 2](#step-2-install-claude-desktop).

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

## Step 3: Install Claude Desktop

### 3.1 Download Claude Desktop

1. Visit: https://claude.ai/download
2. Download **Claude Desktop for Windows**
3. Run the installer
4. Follow installation prompts
5. Sign in to your Claude account

### 3.2 Verify Claude Desktop Installation

1. Launch Claude Desktop from Start Menu
2. Verify you can chat with Claude
3. Close Claude Desktop (we'll configure it next)

---

## Step 4: Copy Manager Files

### 4.1 Create Working Directory

```powershell
New-Item -Path "C:\SLT Internship\MCP\Test 2\mcp_worker" -ItemType Directory -Force
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
```

**Note:** You can use any directory path, but remember it for Step 8.

### 4.2 Copy Manager Files

1. Copy the following files to the directory created above:
   - `manager_live.py` (main manager script)
   - `pyproject.toml` (dependency configuration)
2. Verify the files are in place:

```powershell
dir "C:\SLT Internship\MCP\Test 2\mcp_worker"
```

**Expected Output:**
```
    Directory: C:\SLT Internship\MCP\Test 2\mcp_worker

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----          2/8/2026   3:45 PM           8945 manager_live.py
-a----          2/8/2026   3:45 PM            289 pyproject.toml
```

---

## Step 5: Create Virtual Environment

### 5.1 Why Virtual Environment?

A virtual environment keeps this project's dependencies separate from other Python projects on your computer. This prevents conflicts and makes installation cleaner.

### 5.2 Create Virtual Environment

Open **PowerShell** and run:

```powershell
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
uv venv
```

**Expected Output:**
```
Using Python 3.11.x interpreter at: C:\...
Creating virtualenv at: .venv
Activate with: .venv\Scripts\activate
```

### 5.3 What Just Happened?

- Created a `.venv` folder in your manager directory
- This folder contains an isolated Python environment
- All packages will be installed here

**Note:** You don't need to manually activate the virtual environment when using `uv run` commands (which we'll use later).

---

## Step 6: Install Dependencies

### 6.1 Install Required Python Packages

```powershell
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
uv sync
```

**What does this do?**
- Reads `pyproject.toml` to see what packages are needed
- Downloads and installs all required packages (httpx, mcp)
- Installs them in the virtual environment (`.venv` folder)

**Expected Output:**
```
Resolved XX packages in XXXms
Built 1 package in XXXms
Installed XX packages in XXXms
 + httpx==x.x.x
 + mcp==x.x.x
 ...
```

### 6.2 Verify Installation

```powershell
uv pip list | Select-String "httpx|mcp"
```

**Expected Output:**
```
httpx             x.x.x
mcp               x.x.x
```

---

## Step 7: Configure Worker List

### 7.1 Get Worker Information

For each worker PC, you need:
- **Name:** Descriptive name (e.g., "Friend's Laptop", "Office PC")
- **IP Address:** IPv4 address (e.g., "192.168.1.150")
- **Port:** Usually `8000`

### 7.2 Edit manager_live.py

Open `manager_live.py` in a text editor (Notepad, VS Code, etc.):

```powershell
notepad "C:\SLT Internship\MCP\Test 2\mcp_worker\manager_live.py"
```

### 7.3 Update REAL_WORKERS List

Find this section (lines 8-25):

```python
REAL_WORKERS = [
    {
        "name": "Friend's Laptop",
        "ip": "10.112.207.118",
        "port": 8000
    },
    # Add more real workers here by copying the format above:
    # {
    #     "name": "Office PC",
    #     "ip": "192.168.1.50",
    #     "port": 8000
    # },
]
```

**Replace with your worker(s):**

```python
REAL_WORKERS = [
    {
        "name": "Office PC",           # Change this
        "ip": "192.168.1.150",        # Change this to worker's actual IP
        "port": 8000
    },
]
```

### 7.4 Adding Multiple Workers

To add more workers, just add more dictionaries:

```python
REAL_WORKERS = [
    {
        "name": "Office PC",
        "ip": "192.168.1.150",
        "port": 8000
    },
    {
        "name": "Lab Machine",
        "ip": "192.168.1.200",
        "port": 8000
    },
    {
        "name": "Server Room",
        "ip": "192.168.1.250",
        "port": 8000
    },
]
```

### 7.5 Save the File

Press `Ctrl + S` to save and close Notepad.

---

## Step 8: Configure Claude Desktop

### 8.1 Locate Claude Config File

```powershell
notepad $env:APPDATA\Claude\claude_desktop_config.json
```

If the file doesn't exist, it will create a new one.

### 8.2 Add MCP Server Configuration

**If file is empty**, paste this entire content:

```json
{
  "mcpServers": {
    "worker-monitor": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "C:\\SLT Internship\\MCP\\Test 2\\mcp_worker\\manager_live.py"
      ]
    }
  }
}
```

**If file already has content**, add the worker-monitor section inside `mcpServers`:

```json
{
  "mcpServers": {
    "existing-server": {
      "command": "...",
      "args": ["..."]
    },
    "worker-monitor": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "C:\\SLT Internship\\MCP\\Test 2\\mcp_worker\\manager_live.py"
      ]
    }
  }
}
```

### 8.3 Important: Fix the Path

Replace the path in the third `args` element (after `"run"` and `"python"`) with your **actual path** to `manager_live.py`.

**Rules:**
- Use double backslashes: `\\`
- Use the full absolute path
- Verify the path exists
- Make sure your path is the **third element** in the `args` array (after `"run"` and `"python"`)

**Example paths:**
```json
"args": [
  "run",
  "python",
  "C:\\Users\\YourName\\Documents\\manager_live.py"
]
```
or
```json
"args": [
  "run",
  "python",
  "C:\\Projects\\mcp_worker\\manager_live.py"
]
```

### 8.4 Verify JSON Syntax

Your config should look like valid JSON:
- Curly braces `{}` match
- Commas between entries
- No trailing comma on last entry
- All strings in quotes

### 6.5 Save the File

Press `Ctrl + S` to save and close Notepad.

---

## Step 9: Test Connection

### 9.1 Test Worker from Manager PC

Before starting Claude, test if you can reach the worker:

```powershell
curl http://192.168.1.150:8000/sse
```

Replace `192.168.1.150` with your worker's actual IP.

**Expected Result:** Command completes without timeout errors.

**If connection fails:**
- Verify worker is running on worker PC
- Verify IP address is correct
- Verify both PCs are on same network
- See [Troubleshooting](#troubleshooting)

### 9.2 Test Manager Script

Test if the manager script runs correctly:

```powershell
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
uv run python manager_live.py
```

**Expected Output:**
```
============================================================
Live Worker Monitor MCP Server
============================================================
Configured Real Workers: 1
  1. Office PC - 192.168.1.150:8000

To add more workers: Edit REAL_WORKERS list at top of file

Available tools:
  1. test_worker_connection - Check all workers
  2. get_worker_status - Get first worker's metrics
  3. get_all_workers - Get ALL workers (real + demo)
============================================================
```

Press `Ctrl + C` to stop the script.

---

## Step 10: Use with Claude

### 10.1 Restart Claude Desktop

1. **Close Claude Desktop completely** (if running)
2. **Reopen Claude Desktop** from Start Menu

### 10.2 Verify MCP Connection

Look for a **🔌 plug icon** at the bottom right of the chat input box.

**If you see it:**
1. Click the 🔌 icon
2. You should see **"worker-monitor"** in the list
3. ✅ Success! MCP is connected

**If you DON'T see it:**
- Check Claude Desktop logs (see Troubleshooting)
- Verify config file syntax (Step 6.4)
- Verify path is correct (Step 6.3)
- Try restarting Claude again

### 10.3 Test Worker Connection

In Claude, type:
```
Test the worker connection
```

**Expected Response:**
Claude will call the `test_worker_connection` tool and show results like:
```
I've tested the connection to your worker:

Worker: Office PC
Status: Connected ✓
IP: 192.168.1.150:8000
Message: Reachable!
```

### 10.4 Get Worker Status

In Claude, type:
```
Get the worker status and show me the system metrics
```

**Expected Response:**
Claude will fetch real-time data from the worker PC:
```
Here's the current status of Office PC:

🔋 Battery: 85% (Plugged in)
💻 CPU Usage: 23%
🧮 RAM: 12.5GB / 16GB (78%)
💾 Disk: 250GB / 512GB (48% used)
📊 Uptime: 2 days, 5 hours
```

### 10.5 Get All Workers

In Claude, type:
```
Show me all workers and their status
```

**Expected Response:**
Claude will show both real workers AND demo workers:
```
Total Workers: 4
- Real Workers: 1
- Demo Workers: 3

Real Worker 01: Office PC (Real)
  Status: Success
  Battery: 85%
  CPU: 23%
  RAM: 78%
  Disk: 48% used

Demo Worker 02: Demo Worker 2
  Battery: 25%
  CPU: 78%
  Disk: 92% used ⚠️ (Low storage!)
  
[... more workers ...]
```

---

## Managing Multiple Workers

### Adding a New Worker
 
**Step 1:** Set up the new worker PC using WORKER_SETUP_GUIDE.md

**Step 2:** Get the new worker's IP address

**Step 3:** Edit `manager_live.py`:

```powershell
notepad "C:\SLT Internship\MCP\Test 2\mcp_worker\manager_live.py"
```

**Step 4:** Add to `REAL_WORKERS` list:

```python
REAL_WORKERS = [
    {
        "name": "Office PC",
        "ip": "192.168.1.150",
        "port": 8000
    },
    {
        "name": "New Worker",      # New entry
        "ip": "192.168.1.200",     # New worker's IP
        "port": 8000
    },
]
```

**Step 5:** Save the file

**Step 6:** Restart Claude Desktop

**Step 7:** Ask Claude: "Test worker connection"

### Removing a Worker

**Option 1: Temporary (Worker offline)**
- Just turn off the worker PC
- Manager will show it as "offline" status
- No code changes needed

**Option 2: Permanent**
- Edit `manager_live.py`
- Remove the worker's dictionary from `REAL_WORKERS` list
- Save file
- Restart Claude Desktop

### Viewing Worker Status

Ask Claude:
- "Which workers are online?"
- "Show me all connected workers"
- "Test all worker connections"
- "What's the status of Office PC?"

---

## Removing Demo Data

The manager includes 3 fake demo workers for testing. To remove them:

### Step 1: Open manager_live.py

```powershell
notepad "C:\SLT Internship\MCP\Test 2\mcp_worker\manager_live.py"
```

### Step 2: Delete FAKE_WORKERS Section

Find and **delete lines 27-103** (everything between the markers):

```python
# ========== FAKE DEMO WORKERS - DELETE THIS ENTIRE SECTION TO REMOVE ==========
# ... (all fake worker data) ...
# ========== END FAKE DEMO WORKERS - DELETE UP TO HERE ==========
```

### Step 3: Delete get_all_workers() Function

Find and **delete lines 211-252** (everything between the markers):

```python
# ========== FAKE WORKERS TOOL - DELETE THIS FUNCTION TO REMOVE ==========
# ... (entire function) ...
# ========== END FAKE WORKERS TOOL - DELETE UP TO HERE ==========
```

### Step 4: Save and Restart

- Save the file
- Restart Claude Desktop
- Now only real workers will be shown

---

## Troubleshooting

### Problem: MCP server not showing in Claude

**Error:** No 🔌 icon in Claude Desktop

**Solution:**

1. Check Claude Desktop logs:
   ```powershell
   notepad $env:APPDATA\Claude\logs\mcp.log
   ```

2. Common issues in logs:
   - **"File not found"** → Fix path in config (Step 8.3)
   - **"Syntax error"** → Fix JSON syntax (Step 8.4)
   - **"Module not found"** → Install dependencies (Step 6)
   - **"uv not found"** → Install uv (Step 2)

3. Verify config file:
   ```powershell
   cat $env:APPDATA\Claude\claude_desktop_config.json
   ```

4. Test uv command:
   ```powershell
   uv --version
   ```

5. Test manager script manually:
   ```powershell
   cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
   uv run python manager_live.py
   ```

---

### Problem: Worker connection timeout

**Error:** Claude says "Cannot connect to worker"

**Solution:**

1. Verify worker is running on worker PC

2. Test from PowerShell:
   ```powershell
   curl http://<WORKER_IP>:8000/sse
   ```

3. Check same network:
   ```powershell
   ping <WORKER_IP>
   ```

4. Verify IP in manager_live.py matches worker's actual IP

5. Check worker's firewall (see WORKER_SETUP_GUIDE.md)

---

### Problem: Wrong data or outdated data

**Error:** Data seems incorrect or old

**Solution:**

1. Worker data is fetched in real-time
2. Wait 1-2 seconds between requests
3. Ask Claude: "Get fresh worker status"
4. Restart worker PC if data seems frozen

---

### Problem: Multiple workers, only one shows

**Error:** Added multiple workers but only first one appears

**Solution:**

1. Verify `REAL_WORKERS` list has all workers:
   ```powershell
   Select-String -Path "C:\SLT Internship\MCP\Test 2\mcp_worker\manager_live.py" -Pattern "REAL_WORKERS" -Context 0,20
   ```

2. Verify JSON syntax (commas between entries)

3. Restart Claude Desktop

4. Ask Claude: "Test ALL worker connections"

---

### Problem: UnicodeEncodeError

**Error:**
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Solution:**

This should already be fixed in the provided `manager_live.py`. If you see this:

1. Verify you're using the latest version of the file
2. The startup section should use `sys.stderr.write()` not `print()`

---

### Problem: httpx or mcp not found

**Error:**
```
ModuleNotFoundError: No module named 'httpx'
```
or
```
ModuleNotFoundError: No module named 'mcp'
```

**Solution:**
1. Make sure you have `pyproject.toml` in the directory
2. Reinstall dependencies:
   ```powershell
   cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
   uv sync
   ```
3. If that doesn't work, recreate virtual environment:
   ```powershell
   Remove-Item -Recurse -Force .venv
   uv venv
   uv sync
   ```

---

### Problem: uv not found

**Error:**
```
'uv' is not recognized as an internal or external command
```

**Solution:**
1. Install uv:
   ```powershell
   pip install uv
   ```
2. Close and reopen PowerShell
3. Restart Claude Desktop after installing uv

---

### Problem: Config file location unknown

**Windows paths to check:**
```
C:\Users\<YourName>\AppData\Roaming\Claude\claude_desktop_config.json
%APPDATA%\Claude\claude_desktop_config.json
```

**Find it:**
```powershell
dir $env:APPDATA\Claude\claude_desktop_config.json
```

---

## Advanced Configuration

### Custom Port

If worker uses a different port (not 8000):

```python
REAL_WORKERS = [
    {
        "name": "Office PC",
        "ip": "192.168.1.150",
        "port": 8080              # Custom port
    },
]
```

### Multiple Networks

If workers are on different networks, use full IPs or VPN addresses:

```python
REAL_WORKERS = [
    {
        "name": "Local Office",
        "ip": "192.168.1.150",
        "port": 8000
    },
    {
        "name": "Remote Office",
        "ip": "10.0.0.50",         # Different network
        "port": 8000
    },
]
```

### Worker Names

Use descriptive names for easy identification:

```python
REAL_WORKERS = [
    {
        "name": "CEO Laptop",
        "ip": "192.168.1.100",
        "port": 8000
    },
    {
        "name": "Server Room - Rack 3",
        "ip": "192.168.1.200",
        "port": 8000
    },
]
```

---

## Example Claude Queries

### System Monitoring
```
"Show me all workers with low disk space"
"Which workers have battery below 20%?"
"Compare CPU usage across all workers"
"Show me the worker with highest RAM usage"
```

### Status Checks
```
"Are all workers online?"
"Test connection to all workers"
"Show me offline workers"
"What's the uptime of Office PC?"
```

### Analysis
```
"Which worker has the best performance?"
"Find workers that need attention"
"Show me workers with high CPU usage"
"Compare network usage across workers"
```

### Filtering
```
"Show only workers with more than 16GB RAM"
"List workers with disk usage over 80%"
"Which workers are unplugged?"
"Show workers that have been running for more than 7 days"
```

---

## Best Practices

### Security
1. Only use on trusted networks
2. Workers have no authentication - ensure network security
3. Don't expose to public internet
4. Keep worker list private

### Performance
1. Don't query all workers too frequently (wait 2-3 seconds between requests)
2. Use `get_worker_status()` for single worker
3. Use `get_all_workers()` for comparison/analysis

### Maintenance
1. Update worker IPs when changed
2. Remove workers that are permanently offline
3. Keep Python and dependencies updated
4. Restart Claude Desktop after config changes

### Organization
1. Use clear, descriptive worker names
2. Group workers logically (by location, department, etc.)
3. Document which physical machine each worker represents

---

## Quick Reference Card

### Files Needed
- `manager_live.py` - Manager script
- `pyproject.toml` - Dependency configuration
- `claude_desktop_config.json` - Claude configuration

### Dependencies
```powershell
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
uv sync
```

### Config Location
```
%APPDATA%\Claude\claude_desktop_config.json
```

### Config Format
```json
{
  "mcpServers": {
    "worker-monitor": {
      "command": "uv",
      "args": ["run", "python", "C:\\... path to manager_live.py"]
    }
  }
}
```

### Test Connection
```powershell
curl http://<WORKER_IP>:8000/sse
```

### Test Manager Script
```powershell
cd "C:\SLT Internship\MCP\Test 2\mcp_worker"
uv run python manager_live.py
```

### Add Worker
Edit `REAL_WORKERS` in `manager_live.py`

### Remove Demo Data
Delete sections marked with `==========`

### Restart After Changes
Always restart Claude Desktop

---

## Summary Checklist

Before using with Claude, verify:

- ✅ Python 3.11+ installed and in PATH
- ✅ uv package manager installed (`uv --version`)
- ✅ Claude Desktop installed and signed in
- ✅ Virtual environment created (`.venv` folder exists)
- ✅ Dependencies installed (`uv sync` completed)
- ✅ `manager_live.py` and `pyproject.toml` copied to known location
- ✅ Worker IPs added to `REAL_WORKERS` list
- ✅ Claude config file updated with correct path and `uv` command
- ✅ JSON syntax valid (no errors)
- ✅ Worker PCs are running and accessible
- ✅ Connection test successful
- ✅ Manager script test successful (`uv run python manager_live.py`)
- ✅ Claude Desktop restarted
- ✅ 🔌 icon visible in Claude
- ✅ Test query works in Claude

---

## Support Information

**Project:** MCP Worker System Monitoring Manager  
**File:** manager_live.py  
**MCP Server Name:** worker-monitor  
**Protocol:** HTTP + SSE (Server-Sent Events)

**For Issues:**
1. Check all steps in this guide
2. Review troubleshooting section
3. Verify worker PCs are set up correctly (WORKER_SETUP_GUIDE.md)
4. Check Claude Desktop logs
5. Test network connectivity to workers

---

**End of Manager Setup Guide**
