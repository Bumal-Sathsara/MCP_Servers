from mcp.server.fastmcp import FastMCP
import psutil
import uvicorn
from starlette.applications import Starlette
from starlette.routing import Route
from starlette.responses import StreamingResponse
from sse_starlette.sse import EventSourceResponse
import json

# 1. Initialize FastMCP
mcp = FastMCP("Worker-One")

# 2. Add the tool
@mcp.tool()
def get_worker_status():
    """Returns the battery and system status of this worker laptop."""
    battery = psutil.sensors_battery()
    return {
        "battery_percent": f"{battery.percent}%" if battery else "N/A",
        "plugged_in": battery.power_plugged if battery else "N/A",
        "cpu_usage": f"{psutil.cpu_percent(interval=1)}%",
        "ram_usage": f"{psutil.virtual_memory().percent}%",
        "disk_usage": f"{psutil.disk_usage('/').percent}%"
    }

async def handle_sse(request):
    """Handle SSE connections and tool calls"""
    if request.method == "POST":
        # Handle tool call
        body = await request.json()
        tool_name = body.get("params", {}).get("name", "")
        
        if tool_name == "get_worker_status":
            result = get_worker_status()
            return StreamingResponse(
                iter([f"data: {json.dumps(result)}\n\n"]),
                media_type="text/event-stream"
            )
    
    return StreamingResponse(
        iter([]),
        media_type="text/event-stream"
    )

if __name__ == "__main__":
    # Create Starlette app with SSE endpoint
    app = Starlette(routes=[
        Route("/sse", handle_sse, methods=["GET", "POST"]),
        Route("/sse/tools/call", handle_sse, methods=["POST"]),
    ])
    
    print("=" * 50)
    print("Worker is active at port 8000")
    print("Listening on all network interfaces (0.0.0.0:8000)")
    print("=" * 50)
    
    # Run with uvicorn on all interfaces
    uvicorn.run(app, host="0.0.0.0", port=8000)